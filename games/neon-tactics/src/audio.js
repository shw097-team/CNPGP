// Original WebAudio synthesis for Neon Tactics. No external audio/media.

export class NeonAudio {
  constructor(settings) {
    this.settings = settings;
    this.ctx = null;
    this.unlocked = false;
    this.ambient = [];
  }

  setSettings(settings) {
    this.settings = settings;
    this.syncAmbient();
  }

  async unlock() {
    const Ctx = globalThis.AudioContext || globalThis.webkitAudioContext;
    if (!Ctx) return false;
    if (!this.ctx) this.ctx = new Ctx();
    if (this.ctx.state === "suspended") {
      try {
        await this.ctx.resume();
      } catch {
        return false;
      }
    }
    this.unlocked = true;
    this.syncAmbient();
    return true;
  }

  tone(freq, duration = 0.1, type = "sine", gain = 0.04, delay = 0, slideTo = null) {
    if (!this.settings.sfx || !this.ctx || !this.unlocked) return;
    const now = this.ctx.currentTime + delay;
    const osc = this.ctx.createOscillator();
    const vol = this.ctx.createGain();
    osc.type = type;
    osc.frequency.setValueAtTime(freq, now);
    if (slideTo) osc.frequency.exponentialRampToValueAtTime(slideTo, now + duration);
    vol.gain.setValueAtTime(0.0001, now);
    vol.gain.exponentialRampToValueAtTime(gain, now + 0.012);
    vol.gain.exponentialRampToValueAtTime(0.0001, now + duration);
    osc.connect(vol).connect(this.ctx.destination);
    osc.start(now);
    osc.stop(now + duration + 0.03);
  }

  click() {
    this.tone(680, 0.055, "square", 0.018);
  }

  select() {
    this.tone(520, 0.08, "triangle", 0.035);
    this.tone(780, 0.12, "sine", 0.03, 0.045);
  }

  hit(side) {
    const base = side === "player" ? 310 : 240;
    this.tone(base, 0.075, "sawtooth", 0.022, 0, base * 0.62);
  }

  pulse() {
    this.tone(160, 0.38, "sawtooth", 0.05, 0, 760);
    this.tone(660, 0.3, "sine", 0.035, 0.06);
  }

  heal() {
    this.tone(660, 0.13, "sine", 0.025, 0, 880);
  }

  victory() {
    [392, 523.25, 659.25, 783.99, 1046.5].forEach((f, i) =>
      this.tone(f, 0.3, i % 2 ? "triangle" : "sine", 0.052, i * 0.085),
    );
  }

  defeat() {
    [293.66, 246.94, 207.65, 174.61].forEach((f, i) =>
      this.tone(f, 0.3, "sawtooth", 0.03, i * 0.12, f * 0.8),
    );
  }

  syncAmbient() {
    const want = this.unlocked && this.settings.music && this.ctx;
    if (!want) {
      for (const osc of this.ambient) {
        try {
          osc.stop();
        } catch {
          /* already stopped */
        }
      }
      this.ambient = [];
      return;
    }
    if (this.ambient.length) return;
    for (const [freq, gain] of [
      [55, 0.02],
      [82.41, 0.011],
      [110, 0.007],
    ]) {
      const osc = this.ctx.createOscillator();
      const vol = this.ctx.createGain();
      osc.type = "triangle";
      osc.frequency.value = freq;
      vol.gain.value = gain;
      osc.connect(vol).connect(this.ctx.destination);
      osc.start();
      this.ambient.push(osc);
    }
  }
}
