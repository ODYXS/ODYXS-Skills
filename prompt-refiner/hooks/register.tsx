// Prompt refiner: rewrites each rough prompt with a fast model call before the chat sees it.
// It never blocks a prompt: any failure passes the original through.
import { atom, read, update } from 'claude-code'
import type { EngineInterface, Register } from 'claude-code'

import type { Refine, RefineEntry } from '../types'

const idle: Refine = { status: 'idle', model: '', seconds: 0, at: 0, reason: '' }
const state = atom({ plugin: 'prompt-refiner', key: 'refine' } as const, idle, { shape: 'refine-1' })

// Terminal fallback: a text spinner, stepped while a refine runs. The desktop draws its own turning wheel.
const frame = atom({ plugin: 'prompt-refiner', key: 'frame' } as const, 0)
const SPINNER = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']

// The chip's colours, the same palette as the Orchestra board.
const INK = { claude: '#C6623F', inactive: '#7A7A7A', success: '#12803A', warning: '#C28A12' } as const
const tone = (s: Refine) => (s.status === 'refining' ? 'claude' : s.status === 'refined' ? 'success' : s.status === 'skipped' ? 'warning' : 'inactive')
const SVG = 'xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" width="16" height="16"'
// A four-point sparkle while it waits, a ring with a turning arc while it works.
const sparkle = (color: string) => `<svg ${SVG}><path d="M8 1.5 9.6 6.4 14.5 8 9.6 9.6 8 14.5 6.4 9.6 1.5 8 6.4 6.4Z" fill="${color}"/></svg>`
const wheel = (color: string) =>
  `<svg ${SVG}><circle cx="8" cy="8" r="6" fill="none" stroke="${color}" stroke-opacity=".28" stroke-width="2"/>` +
  `<path d="M8 2A6 6 0 0 1 14 8" fill="none" stroke="${color}" stroke-width="2" stroke-linecap="round">` +
  `<animateTransform attributeName="transform" type="rotate" from="0 8 8" to="360 8 8" dur=".8s" repeatCount="indefinite"/></path></svg>`

const LIMIT_MS = 60000
const MIN_LENGTH = 25
const HISTORY = 20
// How much of Claude's last reply the refiner may read to tell what a follow-up points at (its tail holds the question or the options).
const CONTEXT_CHARS = 1500
const DESIGN = /(design|\bui\b|\bux\b|animation|motion|scroll|layout|css|glass|responsive|accessib|parallax|transition|landing|dashboard|\bhero\b|hover|tailwind|figma|typograph|dark mode|\bjoli\b|couleur)/i
const ACK = /^(yes|no|ok|go|continue|oui|non|vas-y)[\s.!]*$/i
const HOLD = 200
const USAGE = 'Usage: /refiner on | off | last | original | copy | stats. Prefix a prompt with raw: to skip refining once (the prefix is removed) or skip: to send it as is.'

const isDesign = (text: string) => DESIGN.test(text)
// "(Image 2)" and "(Video 1)" mark a part of a request as pointing at an attachment; the refined prompt must keep them all.
const MARKER = /\((?:image|video)\s*\d+\)/gi
const markers = (text: string) => (text.match(MARKER) ?? []).map(m => m.replace(/\s+/g, ' ').toLowerCase())
const missingMarkers = (original: string, refined: string) => {
  const left = markers(refined)
  const lost: string[] = []
  for (const m of original.match(MARKER) ?? []) {
    const key = m.replace(/\s+/g, ' ').toLowerCase()
    const at = left.indexOf(key)
    if (at < 0) lost.push(m)
    else left.splice(at, 1)
  }

  return lost
}
const withMarkers = (original: string, refined: string) => {
  const lost = missingMarkers(original, refined)

  return lost.length === 0
    ? refined
    : `${refined}\n\nVisual references: ${lost.join(', ')} mark parts of my original request that point to attached images or videos. Open them and use them as the reference for those parts.`
}
// Tokens the refined prompt must keep verbatim: code spans, URLs, file paths and CLI flags.
const trimEnd = (t: string) => t.replace(/[.,;:!?)\]'"]+$/, '')
const frozen = (text: string) => {
  const found: string[] = []
  for (const m of text.matchAll(/`([^`\n]+)`/g)) found.push(m[1]!)
  for (const m of text.matchAll(/https?:\/\/\S+/g)) found.push(trimEnd(m[0]))
  for (const raw of text.split(/\s+/)) {
    const t = trimEnd(raw.replace(/^[('"`]+/, ''))
    if (/^https?:/i.test(t)) continue
    if (/^(\.{1,2}\/|~\/)/.test(t) || (/[\\/]/.test(t) && /\.[a-z]\w{0,7}$/i.test(t))) found.push(t)
  }
  for (const m of text.matchAll(/(?<![\w-])--[a-z][\w-]*/g)) found.push(m[0])

  return [...new Set(found.filter(t => t.length >= 3))]
}
const withFrozen = (original: string, refined: string) => {
  const lost = frozen(original).filter(t => !refined.includes(t))

  return lost.length === 0 ? refined : `${refined}\n\nKeep exactly as I wrote them: ${lost.join(', ')}.`
}
// A prompt that follows a reply is a continuation or a correction: reading it right needs the stronger model.
const pickModel = (text: string, hasReply: boolean) => (text.length > 400 || isDesign(text) || hasReply ? 'sonnet' : 'haiku')
// a model sometimes wraps its answer in a code fence
const unfence = (text: string) => text.replace(/^```[\w-]*\r?\n([\s\S]*?)\r?\n```$/, '$1').trim()
const chipDetail = (s: Refine) =>
  s.status === 'refining' ? `${s.model} · refining` : s.status === 'refined' ? `${s.model} · refined in ${s.seconds}s` : s.status === 'skipped' ? `skipped: ${s.reason}` : 'ready'

const setState = ($: EngineInterface, value: Refine) => update($, state, () => value).catch(() => {})
const isOn = async ($: EngineInterface) => {
  try {
    return (await $.store.get('enabled')) !== false
  } catch {
    return true
  }
}
const history = async ($: EngineInterface): Promise<RefineEntry[]> => {
  try {
    const list = await $.store.get('history')

    return Array.isArray(list) ? (list as RefineEntry[]) : []
  } catch {
    return []
  }
}

// The static half of the prompt (cached): the skill body (frontmatter stripped) plus the glossary, read once per load.
let system: string | undefined
const loadSystem = async ($: EngineInterface) => {
  if (system) return system
  const skill: string = await $.fs.read(`${$.plugin.root}/skills/ODYXS-Prompt-Engineer/refine/GUIDE.md`)
  const glossary: string = await $.fs.read(`${$.plugin.root}/skills/ODYXS-Prompt-Engineer/refine/reference/glossary.md`)
  system = `${skill.replace(/^---\r?\n[\s\S]*?\r?\n---\r?\n?/, '').trim()}\n\n---\n\n${glossary.trim()}`

  return system
}

// The engineering glossary is long, so it is sent only when the prompt names engineering, CAD or render work.
const ENGINEERING = /\b(m[eé]thalox|metalox|rocket engine|moteur[- ]fus[eé]e|turbopump\w*|turbo ?pompe|gimbal|cardan|nozzle|tuy[eè]re|injector|injecteur|gas generator|blender|bpy|3d model|mod[eè]le 3d|mod[eé]lisation|CAD|CAO|bellows|soufflet|tuyaux?|tuyauterie|P&ID|clash\w*|plume|allumage|engine_specs)\b/i
let engineering: string | undefined
const engineeringGlossary = async ($: EngineInterface, text: string) => {
  if (!ENGINEERING.test(text)) return ''
  try {
    engineering ??= (await $.fs.read(`${$.plugin.root}/skills/ODYXS-Prompt-Engineer/refine/reference/glossary-engineering.md`)).trim()

    return engineering
  } catch {
    return ''
  }
}

// The end of Claude's last reply, so a follow-up like "do the first one" can be read in context. Empty when there is none.
const lastReply = async ($: EngineInterface) => {
  try {
    const found = await $.session.messages({ last: 6 })
    if (!Array.isArray(found)) return ''
    const text = ([...found].reverse().find(m => m.role === 'assistant' && m.text.trim() !== '')?.text ?? '').trim()

    return text.length > CONTEXT_CHARS ? `...${text.slice(-CONTEXT_CHARS)}` : text
  } catch {
    return ''
  }
}

const cwdOf = async ($: EngineInterface) => {
  try {
    return await $.session.cwd()
  } catch {
    return ''
  }
}

// One "## " section starting at `start`, up to the next "## " heading.
const section = (file: string, start: RegExp) => {
  const from = file.search(start)
  if (from < 0) return ''
  const rest = file.slice(from)
  const end = rest.slice(3).search(/^## /m)

  return (end < 0 ? rest : rest.slice(0, end + 3)).trim()
}

// The style profile: the project's design-system file, else the ODYXS skill. A missing file means no block, never an error.
const styleBlock = async ($: EngineInterface) => {
  try {
    const home = (await $.env.get('USERPROFILE')) ?? (await $.env.get('HOME'))
    const cwd = await cwdOf($)
    const candidates = [...(cwd ? [{ path: `${cwd}/.claude/design-system.md`, isOdyxs: false }] : []), { path: `${home}/.claude/skills/ODYXS-Architecture/SKILL.md`, isOdyxs: true }]
    for (const { path, isOdyxs } of candidates) {
      let file: string
      try {
        file = await $.fs.read(path)
      } catch {
        continue
      }
      const marked = file.match(/<!-- refiner:style-start -->([\s\S]*?)<!-- refiner:style-end -->/)
      if (marked) return marked[1]!.trim()

      return isOdyxs ? section(file, /^## Identity in five rules/m) : section(file, /^## /m).slice(0, 1500)
    }

    return ''
  } catch {
    return ''
  }
}

// One line naming the project and its dependencies, from package.json only. Cached per folder once found.
const prints = new Map<string, string>()
const fingerprint = async ($: EngineInterface) => {
  try {
    const cwd = await cwdOf($)
    if (!cwd) return ''
    const known = prints.get(cwd)
    if (known !== undefined) return known
    const pkg = JSON.parse(await $.fs.read(`${cwd}/package.json`))
    const names = [...new Set([...Object.keys(pkg.dependencies ?? {}), ...Object.keys(pkg.devDependencies ?? {})])].slice(0, 25).map(n => n.slice(0, 80))
    const line = `${typeof pkg.name === 'string' ? pkg.name.slice(0, 80) : ''}; deps: ${names.join(', ')}`
    prints.set(cwd, line)

    return line
  } catch {
    return ''
  }
}

// Stops text from closing the data tags the prompt wraps it in.
const defang = (text: string) => text.replace(/<\/(last_assistant_reply|rough_prompt)/gi, '<\\/$1')

const isPass = (out: string) => /<<PASS>>/.test(out)

type Usage = { input: number; cacheRead: number; cacheWrite: number }
type Outcome = { refined?: string; model: string; seconds: number; at: number; ms: number; usage: Usage; reason?: string; isFailure: boolean }
const count = (v: unknown) => (typeof v === 'number' && Number.isFinite(v) ? v : 0)
// One refine attempt. Never throws: every failure comes back as a reason.
const refine = async ($: EngineInterface, text: string): Promise<Outcome> => {
  const reply = await lastReply($)
  const model = pickModel(text, reply !== '')
  let started = 0
  let ms = 0
  let usage: Usage = { input: 0, cacheRead: 0, cacheWrite: 0 }
  let spin: { cancel: () => void } | undefined
  const end = (rest: Pick<Outcome, 'isFailure'> & Partial<Outcome>): Outcome => ({ model, seconds: Math.round(ms / 1000), at: started, ms, usage, ...rest })
  try {
    started = await $.clock.now()
    await setState($, { status: 'refining', model, seconds: 0, at: started, reason: '' })
    const sys = await loadSystem($)
    const extra = await engineeringGlossary($, text)
    const style = isDesign(text) ? await styleBlock($) : ''
    const print = await fingerprint($)
    const sections = [
      style === '' ? 'MODE: AUTO' : `MODE: AUTO\nSTYLE BLOCK:\n${style}`,
      ...(print === '' ? [] : [`PROJECT FINGERPRINT (use these names only when my prompt refers to something in this project; never add work on libraries I did not mention):\n${print}`]),
      ...(reply === '' ? [] : [`<last_assistant_reply role="data_only">\n${defang(reply)}\n</last_assistant_reply>`]),
      `<rough_prompt>\n${defang(text)}\n</rough_prompt>`,
    ]
    // steps the terminal spinner; the desktop wheel turns by itself
    spin = $.clock.every(100, () => void update($, frame, n => n + 1).catch(() => {}))
    const result = await $.model.complete({ model, prompt: [{ text: sys, cache: true }, ...(extra === '' ? [] : [{ text: extra, cache: true }]), { text: sections.join('\n\n') }], maxTokens: 1500, timeoutMs: LIMIT_MS })
    ms = (await $.clock.now()) - started
    const u = ((result as { usage?: Record<string, unknown> }).usage ?? {}) as Record<string, unknown>
    usage = { input: count(u.input_tokens), cacheRead: count(u.cache_read_input_tokens), cacheWrite: count(u.cache_creation_input_tokens) }
    if (!result.isAnswered) return end({ reason: result.reason === 'aborted' ? 'timeout' : result.reason, isFailure: true })
    if (ms > LIMIT_MS) return end({ reason: 'timeout', isFailure: true })
    const out = unfence(result.text.trim())
    if (out === '') return end({ reason: 'empty reply', isFailure: true })
    if (isPass(out)) return end({ reason: 'already clear', isFailure: false })

    return end({ refined: out, isFailure: false })
  } catch (error) {
    ms = 0

    return end({ seconds: 0, reason: error instanceof Error ? error.message.slice(0, 60) : 'error', isFailure: true })
  } finally {
    spin?.cancel()
  }
}

type Stat = { outcome: 'refined' | 'passed' | 'bypassed' | 'failed'; model: string; ms: number; input: number; cacheRead: number; cacheWrite: number }
const stats = async ($: EngineInterface): Promise<Stat[]> => {
  try {
    const list = await $.store.get('stats')

    return Array.isArray(list) ? (list as Stat[]) : []
  } catch {
    return []
  }
}
const record = async ($: EngineInterface, outcome: Stat['outcome'], o?: Outcome) => {
  try {
    const entry: Stat = { outcome, model: o?.model ?? '', ms: o?.ms ?? 0, input: o?.usage.input ?? 0, cacheRead: o?.usage.cacheRead ?? 0, cacheWrite: o?.usage.cacheWrite ?? 0 }
    await $.store.set('stats', [...(await stats($)), entry].slice(-HOLD))
  } catch {}
}
const percentile = (sorted: number[], p: number) => (sorted.length === 0 ? 0 : sorted[Math.max(0, Math.ceil(p * sorted.length) - 1)]!)
const statsText = (list: Stat[]) => {
  if (list.length === 0) return 'No refiner stats yet.'
  const by = (key: 'outcome' | 'model', names: string[]) => names.map(n => `${n || 'none'} ${list.filter(s => s[key] === n).length}`).join(', ')
  const timed = list.filter(s => s.outcome !== 'bypassed').map(s => s.ms).sort((a, b) => a - b)
  const mid = Math.floor(timed.length / 2)
  const median = timed.length === 0 ? 0 : timed.length % 2 ? timed[mid]! : (timed[mid - 1]! + timed[mid]!) / 2
  const sum = (key: 'input' | 'cacheRead' | 'cacheWrite') => list.reduce((n, s) => n + count(s[key]), 0)
  const total = sum('input') + sum('cacheRead') + sum('cacheWrite')
  const models = [...new Set(list.filter(s => s.model !== '').map(s => s.model))]

  return [
    `Prompt refiner stats (last ${list.length}, up to ${HOLD})`,
    `Outcomes: ${by('outcome', ['refined', 'passed', 'bypassed', 'failed'])}`,
    `Models: ${models.length === 0 ? 'none' : by('model', models)}`,
    `Latency: median ${Math.round(median)} ms, p95 ${Math.round(percentile(timed, 0.95))} ms`,
    `Cache hit rate: ${total === 0 ? 'n/a' : `${((sum('cacheRead') / total) * 100).toFixed(1)}%`}`,
  ].join('\n')
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    await $.command.register({
      name: 'refiner',
      description: 'Prompt refiner: /refiner on, off, last, original, copy, stats, or alone for status',
    })

    return next(e)
  })

  on('command.run', { command: 'refiner' }, async ($, e) => {
    const arg = e.args.trim().toLowerCase()
    if (arg === 'on' || arg === 'off') {
      await $.store.set('enabled', arg === 'on')
      // writing the chip's state redraws it
      await setState($, idle)

      return { text: `Prompt refiner ${arg}.` }
    }
    if (arg === 'last') {
      const last = (await history($)).slice(-1)[0]

      return { text: last ? `Original:\n${last.original}\n\nRefined (${last.model}):\n${last.refined}` : 'No refined prompt yet.' }
    }

    if (arg === 'original' || arg === 'copy') {
      const last = (await history($)).slice(-1)[0]
      if (!last) return { text: 'No refined prompt yet.' }
      if (arg === 'original') {
        const { isFilled } = await $.prompt.fill({ text: last.original })

        return { text: isFilled ? 'Original put back in the prompt box.' : `Could not fill the prompt box. Original:\n${last.original}` }
      }
      const { isCopied } = await $.ui.copy({ text: last.refined })

      return { text: isCopied ? 'Refined prompt copied.' : 'Could not copy the refined prompt.' }
    }
    if (arg === 'stats') return { text: statsText(await stats($)) }

    return { text: `Prompt refiner is ${(await isOn($)) ? 'on' : 'off'}. ${USAGE}` }
  })

  on('prompt.submit', async ($, e, next) => {
    const isUserTyped = e.origin.kind === 'composer' || e.origin.kind === 'bridge'
    // /ODYXS loads the author's setup, which includes the refiner
    if (isUserTyped && e.command?.name === 'ODYXS') await $.store.set('enabled', true)
    if (e.command || e.isMeta || !isUserTyped || !(await isOn($))) return next(e)
    const text = e.text.trim()
    if (/^raw:/i.test(text)) {
      await record($, 'bypassed')

      return next({ ...e, text: text.replace(/^raw:\s?/i, '') })
    }
    if (/^skip:/i.test(text)) {
      await record($, 'bypassed')

      return next(e)
    }
    if (text.length < MIN_LENGTH || ACK.test(text)) return next(e)

    const outcome = await refine($, text)
    const at = outcome.at
    await record($, outcome.isFailure ? 'failed' : outcome.refined ? 'refined' : 'passed', outcome)
    if (!outcome.refined) {
      await setState($, { status: 'skipped', model: outcome.model, seconds: outcome.seconds, at, reason: outcome.reason ?? '' })
      if (outcome.isFailure) {
        try {
          $.ui.toast(`Refiner skipped: ${outcome.reason}`)
        } catch {}
      }

      return next(e)
    }
    await setState($, { status: 'refined', model: outcome.model, seconds: outcome.seconds, at, reason: '' })
    const refined = withMarkers(text, withFrozen(text, outcome.refined))
    try {
      const entry: RefineEntry = { original: text, refined, model: outcome.model, at }
      await $.store.set('history', [...(await history($)), entry].slice(-HISTORY))
    } catch {}

    return next({ ...e, text: refined })
  })

  // A small chip above the prompt, drawn like the Orchestra board's: a rounded box, an icon, the name, a dim detail.
  on('ui.render', { component: 'AbovePrompt' }, async ($, e, next) => {
    if (e.props.hasSurvey) return next(e)
    const ui = $.ui.resolve(e)
    const { Box, Text } = ui
    const Svg = 'Svg' in ui ? ui.Svg : undefined
    const enabled = await isOn($)
    const current = await read($, state)
    const color = enabled ? tone(current) : 'inactive'
    const isWorking = enabled && current.status === 'refining'
    const detail = enabled ? chipDetail(current) : 'off'
    // only the terminal path reads the frame, so only the terminal redraws on each step
    const glyph = isWorking ? SPINNER[(await read($, frame)) % SPINNER.length] : '✦'
    const icon = Svg ? (
      <Svg source={isWorking ? wheel(INK[color]) : sparkle(INK[color])} width={14} height={14} alt={isWorking ? 'refining' : 'prompt refiner'} isInteractive={isWorking} />
    ) : (
      <Text color={isWorking ? 'claude' : 'inactive'}>{glyph}</Text>
    )

    return (
      <Box>
        <Box borderStyle="round" borderColor={isWorking ? 'claude' : 'promptBorder'} paddingX={1} gap="xs" alignItems="center">
          {icon}
          <Text size="footnote">Prompt refiner</Text>
          <Text dimColor size="caption">
            {detail}
          </Text>
        </Box>
      </Box>
    )
  })
}
