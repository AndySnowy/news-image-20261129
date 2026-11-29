import os, shutil
# Drop the finished front page into the output folder.
B='''import os, shutil
here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, "entry.png")
dst = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(dst, exist_ok=True)
shutil.copy(src, os.path.join(dst, "entry.png"))
print("wrote", os.path.join(dst, "entry.png"))'''
exec(B)
