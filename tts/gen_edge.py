"""Lời dẫn giọng nam vi-VN-NamMinhNeural qua edge-tts (github.com/rany2/edge-tts).
Mỗi câu tạo riêng để biết chính xác thời điểm hiện phụ đề."""
import asyncio, json, os, subprocess, wave
import edge_tts
from script_vi import S

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'audio')
TMP = os.path.join(HERE, 'tmp_edge'); os.makedirs(TMP, exist_ok=True); os.makedirs(OUT, exist_ok=True)
VOICE, RATE, PITCH = 'vi-VN-NamMinhNeural', '-6%', '-3Hz'
SR, GAP, LEAD = 24000, 0.38, 0.35

async def say(text, mp3):
    if os.path.exists(mp3) and os.path.getsize(mp3) > 2000:
        return
    for k in range(10):
        try:
            await edge_tts.Communicate(text, VOICE, rate=RATE, pitch=PITCH).save(mp3)
            await asyncio.sleep(1.2)
            return
        except Exception as e:
            if os.path.exists(mp3): os.remove(mp3)
            if k == 9: raise
            print('  thử lại', k + 1, type(e).__name__, flush=True)
            await asyncio.sleep(8 + 6 * k)

def pcm(mp3):
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', mp3, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'],
                       capture_output=True, check=True)
    return r.stdout

async def main():
    cues = {}
    for cid, lines in S.items():
        buf, t, cl = [b'\x00\x00' * int(SR * LEAD)], LEAD, []
        for i, (disp, spoken) in enumerate(lines):
            mp3 = os.path.join(TMP, f'{cid}-{i}.mp3')
            await say(spoken or disp, mp3)
            data = pcm(mp3); d = len(data) / 2 / SR
            buf.append(data); cl.append([round(t, 2), round(t + d, 2), disp]); t += d
            gap = GAP * (1.7 if disp.endswith('?') or i == len(lines) - 1 else 1)
            buf.append(b'\x00\x00' * int(SR * gap)); t += gap
        raw = os.path.join(TMP, f'{cid}.wav')
        with wave.open(raw, 'wb') as wf:
            wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes(b''.join(buf))
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', raw, '-af',
                        'highpass=f=60,equalizer=f=140:t=q:w=1:g=2.5,equalizer=f=3500:t=q:w=1.2:g=1.2,'
                        'acompressor=threshold=-20dB:ratio=2.2:attack=6:release=140,loudnorm=I=-16:TP=-1.5:LRA=7',
                        '-ar', '44100', '-ac', '1', '-b:a', '96k', os.path.join(OUT, f'{cid}.mp3')], check=True)
        cues[cid] = {'dur': round(t, 2), 'cues': cl}
        print(cid, round(t, 1), 's', flush=True)
    json.dump(cues, open(os.path.join(OUT, 'cues.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print('total', round(sum(c['dur'] for c in cues.values()) / 60, 2), 'min')

asyncio.run(main())
