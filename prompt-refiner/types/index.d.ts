// What the prompt refiner shows in its chip above the prompt, and what it keeps in history.
export type Refine = {
  status: 'idle' | 'refining' | 'refined' | 'skipped'
  model: string
  seconds: number
  at: number
  // why the last refine was skipped, empty otherwise
  reason: string
}

export type RefineEntry = { original: string; refined: string; model: string; at: number }

declare module 'claude-code' {
  interface PluginState {
    'prompt-refiner': {
      refine: Shaped<Refine>
      frame: number
    }
  }
}
