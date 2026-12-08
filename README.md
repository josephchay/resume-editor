# LaTex Resume and Cover Letter Editor

Ensure MikTex installed (https://miktex.org/download), sometimes packages might be manually asked to be installed. Sample:
![alt text](miscellaneous/image.png)

## Automatic

Editor and generator for @ https://github.com/josephchay/claude-spam-automation-scripts/tree/main/resume-editor

## Manual

Crop sig:
```bash
cd supplements
py crop_signature.py "signature.{ext}"
```

Generate PDFs:
```bash
pdflatex rs.tex
pdflatex cl.tex
```
