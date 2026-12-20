// Original WebAudio synthesis. No audio files, no network, no hidden media.

export class HarborAudio {
  constructor(settings) {
    this.settings = settings;
    this.ctx = null;
    this.ambientNodes = [];
    this.unlocked = false;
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

  tone(freq, duration = 0.12, type = "sine", gain = 0.05, delay = 0, slideTo = null) {
    if (!this.settings.sfx || !this.ctx || !this.unlocked) return;
    const now = this.ctx.currentTime + delay;
    const osc = this.ctx.createOscillator();
    const vol = this.ctx.createGain();
    osc.type = type;
    osc.frequency.setValueAtTime(freq, now);
    if (slideTo) osc.frequency.exponentialRampToValueAtTime(slideTo, now + duration);
    vol.gain.setValueAtTime(0.0001, now);
    vol.gain.exponentialRampToValueAtTime(gain, now + 0.015);
    vol.gain.exponentialRampToValueAtTime(0.0001, now + duration);
    osc.connect(vol).connect(this.ctx.destination);
    osc.start(now);
    osc.stop(now + duration + 0.03);
  }

  click() {
    this.tone(560, 0.06, "triangle", 0.025);
  }

  toggle(lit) {
    if (lit) {
      this.tone(523.25, 0.14, "sine", 0.055);
      this.tone(783.99, 0.18, "triangle", 0.025, 0.03);
    } else {
      this.tone(392, 0.12, "sine", 0.045, 0, 329.63);
    }
  }

  undo() {
    this.tone(480, 0.11, "triangle", 0.035, 0, 360);
  }

  reset() {
    this.tone(330, 0.1, "sine", 0.035);
    this.tone(440, 0.12, "sine", 0.03, 0.08);
  }

  win() {
    const notes = [523.25, 659.25, 783.99, 1046.5, 1318.51];
    notes.forEach((f, i) => this.tone(f, 0.32, i % 2 ? "triangle" : "sine", 0.06, i * 0.085));
  }

  fail() {
    [293.66, 261.63, 220, 196].forEach((f, i) =>
      this.tone(f, 0.26, "sine", 0.045, i * 0.11, f * 0.86),
    );
  }

  syncAmbient() {
    const want = this.unlocked && this.settings.music && this.ctx;
    if (!want) {
      for (const node of this.ambientNodes) {
        try {
          node.stop();
        } catch {
          /* already stopped */
        }
      }
      this.ambientNodes = [];
      return;
    }
    if (this.ambientNodes.length) return;
    const frequencies = [110, 164.81, 220];
    for (const freq of frequencies) {
      const osc = this.ctx.createOscillator();
      const vol = this.ctx.createGain();
      osc.type = "sine";
      osc.frequency.value = freq;
      vol.gain.value = freq === 110 ? 0.018 : 0.008;
      osc.connect(vol).connect(this.ctx.destination);
      osc.start();
      this.ambientNodes.push(osc);
    }
  }
}
