# LaTex Resume and Cover Letter Editor

Ensure MikTex installed (https://miktex.org/download), packages might sometimes be manually asked to install. Sample ss:
![alt text](miscellaneous/image.png)

## Automatic

Editor and generator for @ https://github.com/josephchay/claude-spam-automation-scripts/tree/main/resume-editor

## Manual

place sig pic file at root folder

Crop sig:
```bash
cd supplements
py crop_signature.py "signature.{ext}"
```

more info @ [supplements\README.md](supplements\README.md)

Generate PDFs:
```bash
pdflatex rs.tex
pdflatex cl.tex
```
