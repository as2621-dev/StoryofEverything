import sys,os,glob,site,subprocess,numpy as np
for d in [p for s in site.getsitepackages() for p in glob.glob(s+"/nvidia/*/bin")]+[p for s in sys.path for p in glob.glob(s+"/nvidia/*/bin")]:
    os.environ["PATH"]=d+os.pathsep+os.environ["PATH"];os.add_dll_directory(d)
from faster_whisper import WhisperModel
a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
for s in WhisperModel("large-v3",device="cuda",compute_type="float16").transcribe(a,language="en",word_timestamps=True)[0]:
    print(" ".join(f"{w.word.strip()}@{w.start:.2f}-{w.end:.2f}" for w in s.words))
