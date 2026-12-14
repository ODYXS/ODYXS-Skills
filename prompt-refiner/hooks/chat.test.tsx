// Tests for the prompt refiner: what reaches the chat, which model is asked, and the chip.
import { expect, test } from 'claude-code/testing'
import type { TestBody } from 'claude-code/testing'

type Engine = Parameters<TestBody>[0]
type On = Parameters<TestBody>[1]

type Setup = {
  answer?: (request: { model: string; system?: string; prompt: string }) => unknown
  files?: Record<string, string>
  missing?: string[]
  messages?: { role: 'user' | 'assistant'; text: string; toolUses: [] }[]
}
const ROUGH = 'make the settings page better, it looks old and messy'
const PLAIN = 'rename the variable total to sum in the report script'
const ODYXS = '# ODYXS\n\n## Identity in five rules\n1. Calm.\n2. Glass.\n\n## Other\nignored'
const ok = (text: string) => ({ value: { isAnswered: true, text, usage: { input_tokens: 1, output_tokens: 1 } } })

// The engine side of every call the plugin makes, kept in memory.
const stub = (on: On, setup: Setup = {}) => {
  const seen = { requests: [] as { model: string; system?: string; prompt: string; timeoutMs?: number }[], toasts: [] as string[], landed: [] as string[] }
  const kv = new Map<string, unknown>()
  let now = 1_800_000_000_000
  const files: Record<string, string> = {
    '/p/skills/refine/SKILL.md': '---\nname: refine\n---\nBODY',
    '/p/skills/refine/reference/glossary.md': 'GLOSSARY',
    ...setup.files,
  }
  for (const path of setup.missing ?? []) delete files[path]
  on('store.get', (_, e) => ({ value: kv.get(e.key) ?? null }))
  on('store.set', (_, e) => {
    kv.set(e.key, e.value)

    return { value: undefined }
  })
  on('clock.now', () => ({ value: (now += 1000) }))
  on('env.get', () => ({ value: 'C:/home' }))
  on('fs.read', (_, e) => {
    const file = e.path.replace(/\\/g, '/').replace(/^.*\/\.claude\/skills\//, '/h/').replace(/^.*\/prompt-refiner/, '/p')
    if (!(file in files)) return { deny: 'missing' }

    return { value: files[file] as string }
  })
  on('ui.toast', (_, e) => {
    seen.toasts.push(e.text ?? '')

    return { value: undefined }
  })
  on('command.register', () => ({ value: { command: 'refiner' } }))
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  on('session.messages', () => ({ value: setup.messages ?? [] }))
  on('model.complete', (_, e) => {
    seen.requests.push({ model: e.model, system: e.system, prompt: e.prompt })

    return ((setup.answer ?? (() => ok('REFINED')))(e) as never)
  })
  // the chat: what finally enters
  on('prompt.submit', (_, e) => {
    seen.landed.push(e.text)

    return { text: e.text }
  })

  return { seen, kv, files }
}

const submit = ($: Engine, text: string, extra: Record<string, unknown> = {}) =>
  $.prompt.submit({ text, wait: false, origin: { kind: 'composer' }, ...extra } as never)

test('a rough prompt is rewritten and the chat only gets the refined text', async ($, on) => {
  const { seen, kv } = stub(on, { files: { '/h/ODYXS-Architecture/SKILL.md': ODYXS } })
  await $.session.start({ cwd: '/', surface: 'desktop', isInteractive: true })
  await submit($, ROUGH)
  expect(seen.landed).toEqual(['REFINED'])
  const request = seen.requests[0]!
  expect(request.system).toBe('BODY\n\n---\n\nGLOSSARY')
  // a design prompt carries the ODYXS rules, up to the next heading
  expect(request.prompt).toBe(`MODE: AUTO\nODYXS STYLE BLOCK:\n## Identity in five rules\n1. Calm.\n2. Glass.\n\nROUGH PROMPT:\n${ROUGH}`)
  expect((kv.get('history') as { original: string; refined: string }[])[0]!).toMatchObject({ original: ROUGH, refined: 'REFINED' })
})

test('haiku for a short plain prompt, sonnet for design words or a long one', async ($, on) => {
  const { seen } = stub(on)
  await submit($, PLAIN)
  await submit($, ROUGH)
  await submit($, `${PLAIN} ${'x'.repeat(400)}`)
  expect(seen.requests.map(r => r.model)).toEqual(['haiku', 'sonnet', 'sonnet'])
  // a plain prompt has no style block, and a missing ODYXS file is no error
  expect(seen.requests[0]!.prompt).toBe(`MODE: AUTO\nROUGH PROMPT:\n${PLAIN}`)
  expect(seen.requests[1]!.prompt).toBe(`MODE: AUTO\nROUGH PROMPT:\n${ROUGH}`)
})

for (const [name, text, extra] of [
  ['a slash command', '/compact keep the plan and the open questions', { command: { name: 'compact' } }],
  ['a meta prompt', ROUGH, { isMeta: true }],
  ['another origin', ROUGH, { origin: { kind: 'task-notification' } }],
  ['a short prompt', 'fix the bug', {}],
  ['a bare ack', '   oui   ', {}],
  ['a skip: prompt', `skip: ${ROUGH}`, {}],
] as const) {
  test(`${name} passes through with no model call`, async ($, on) => {
    const { seen } = stub(on)
    await submit($, text, extra)
    expect(seen.requests.length).toBe(0)
    expect(seen.landed).toEqual([text])
  })
}

test('raw: is stripped and sent without a model call', async ($, on) => {
  const { seen } = stub(on)
  await submit($, `raw: ${ROUGH}`)
  expect(seen.requests.length).toBe(0)
  expect(seen.landed).toEqual([ROUGH])
})

test('<<PASS>> keeps the original with no toast', async ($, on) => {
  const { seen } = stub(on, { answer: () => ok(' <<PASS>> ') })
  await submit($, ROUGH)
  expect(seen.landed).toEqual([ROUGH])
  expect(seen.toasts).toEqual([])
})

test('a code fence around the answer is removed', async ($, on) => {
  const { seen } = stub(on, { answer: () => ok('```\nclean prompt\n```') })
  await submit($, ROUGH)
  expect(seen.landed).toEqual(['clean prompt'])
})

for (const [name, answer, reason] of [
  ['a timeout', () => ({ value: { isAnswered: false, reason: 'aborted', usage: {} } }), 'timeout'],
  ['an api error', () => ({ value: { isAnswered: false, reason: 'api-error', status: 529, error: 'overloaded', usage: {} } }), 'api-error'],
  ['an empty reply', () => ok('  '), 'empty reply'],
] as const) {
  test(`${name} falls back to the original and says so in a toast`, async ($, on) => {
    const { seen } = stub(on, { answer })
    await submit($, ROUGH)
    expect(seen.landed).toEqual([ROUGH])
    expect(seen.toasts).toEqual([`Refiner skipped: ${reason}`])
  })
}

test('a missing skill file falls back to the original', async ($, on) => {
  const { seen } = stub(on, { missing: ['/p/skills/refine/SKILL.md'] })
  await submit($, ROUGH)
  expect(seen.landed).toEqual([ROUGH])
  expect(seen.requests.length).toBe(0)
  expect(seen.toasts.length).toBe(1)
})

test('/refiner off stops refining, on resumes, last shows the pair', async ($, on) => {
  const { seen } = stub(on)
  const run = (args: string) => command($, args)
  expect((await run('off')).text).toBe('Prompt refiner off.')
  await submit($, ROUGH)
  expect(seen.requests.length).toBe(0)
  expect((await run('')).text).toContain('is off')
  expect((await run('on')).text).toBe('Prompt refiner on.')
  await submit($, ROUGH)
  expect(seen.requests.length).toBe(1)
  const last = (await run('last')).text ?? ''
  expect(last).toContain(`Original:\n${ROUGH}`)
  expect(last).toContain('Refined (sonnet):\nREFINED')
})

test('history keeps the last 20', async ($, on) => {
  const { kv } = stub(on)
  for (let i = 0; i < 22; i++) await submit($, `${PLAIN} number ${i}`)
  const list = kv.get('history') as { original: string }[]
  expect(list.length).toBe(20)
  expect(list[19]!.original).toContain('number 21')
})

const command = ($: Engine, args: string) =>
  $.command.run({ command: 'refiner', args, origin: { kind: 'composer' }, presentation: { isFullscreen: false, columns: 80 } })

const chip = async ($: Engine) => {
  const ui = await $.ui.mount({ plugin: 'prompt-refiner', component: 'AbovePrompt', surface: 'desktop', props: { hasSurvey: false } as never })
  const text = (await ui.find({ type: 'Text', text: /^(ready|off|skipped: |\w+ · )/ }))?.text
  await ui.unmount()

  return text
}

test('the chip reads idle, then refined with seconds and model', async ($, on) => {
  stub(on)
  expect(await chip($)).toBe('ready')
  await submit($, ROUGH)
  expect(await chip($)).toBe('sonnet · refined in 1s')
})

test('the chip reads skipped with the reason, and off when disabled', async ($, on) => {
  stub(on, { answer: () => ({ value: { isAnswered: false, reason: 'aborted', usage: {} } }) })
  await submit($, ROUGH)
  expect(await chip($)).toBe('skipped: timeout')
  await command($, 'off')
  expect(await chip($)).toBe('off')
})

test('image and video markers the model dropped are put back, kept ones are not doubled', async ($, on) => {
  const { seen } = stub(on, { answer: () => ok('Goal: a hero like the reference.') })
  await submit($, 'make the hero look like this (Image 2) with the motion of (Video 1) please')
  expect(seen.landed[0]).toContain('Goal: a hero like the reference.')
  expect(seen.landed[0]).toContain('Visual references: (Image 2), (Video 1)')
})

test('markers the model kept add nothing', async ($, on) => {
  const { seen } = stub(on, { answer: () => ok('Goal: match the layout in (Image 2) and the motion in (Video 1).') })
  await submit($, 'make the hero look like this (Image 2) with the motion of (Video 1) please')
  expect(seen.landed[0]).toBe('Goal: match the layout in (Image 2) and the motion in (Video 1).')
})

test('the end of claude last reply goes to the model as context, and only the end', async ($, on) => {
  const long = `${'a'.repeat(2000)} Option 1: fix the Day mood. Option 2: add a changelog.`
  const { seen } = stub(on, { messages: [{ role: 'user', text: 'hi', toolUses: [] }, { role: 'assistant', text: long, toolUses: [] }, { role: 'user', text: 'ok', toolUses: [] }] })
  await submit($, 'do the first option and then the second one please')
  const prompt = seen.requests[0]!.prompt
  expect(prompt).toContain("CONVERSATION CONTEXT (Claude's last reply, only to tell what the prompt points at):\n...")
  expect(prompt).toContain('Option 2: add a changelog.\n\nROUGH PROMPT:\ndo the first option')
  expect(prompt).not.toContain('a'.repeat(1700))
})

test('no earlier reply means no context block', async ($, on) => {
  const { seen } = stub(on)
  await submit($, PLAIN)
  expect(seen.requests[0]!.prompt).toBe(`MODE: AUTO\nROUGH PROMPT:\n${PLAIN}`)
})
