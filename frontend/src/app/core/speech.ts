/** Browser speech synthesis and recognition: free, no API key. */
export function speak(text: string, rate = 0.95) {
  speechSynthesis.cancel();
  const u = new SpeechSynthesisUtterance(text);
  u.lang = 'de-DE';
  u.rate = rate;
  u.voice = speechSynthesis.getVoices().find((v) => v.lang.startsWith('de')) ?? null;
  speechSynthesis.speak(u);
}

export const Recognition: any = (window as any).SpeechRecognition ?? (window as any).webkitSpeechRecognition;

export function listen(onText: (t: string) => void, onEnd: () => void) {
  const r = new Recognition();
  r.lang = 'de-DE';
  r.continuous = true;
  r.onresult = (e: any) => {
    for (let i = e.resultIndex; i < e.results.length; i++) if (e.results[i].isFinal) onText(e.results[i][0].transcript.trim());
  };
  r.onend = onEnd;
  r.start();
  return r;
}
