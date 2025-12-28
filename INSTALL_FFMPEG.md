# FFmpeg Installation Guide for Windows

## Quick Install (Recommended)

### Option 1: Using Chocolatey
If you have Chocolatey installed:
```powershell
choco install ffmpeg
```

### Option 2: Manual Installation

1. **Download FFmpeg:**
   - Go to https://www.gyan.dev/ffmpeg/builds/
   - Download "ffmpeg-release-essentials.zip"

2. **Extract and Setup:**
   - Extract the ZIP file to `C:\ffmpeg`
   - Add `C:\ffmpeg\bin` to your system PATH

3. **Add to PATH:**
   - Open Start Menu → Search "Environment Variables"
   - Click "Environment Variables" button
   - Under "System variables", find "Path" and click "Edit"
   - Click "New" and add: `C:\ffmpeg\bin`
   - Click OK on all windows

4. **Verify Installation:**
   ```powershell
   ffmpeg -version
   ```

## After Installation

Restart your command prompt/PowerShell and run:
```bash
cd "c:\Users\LENOVO\OneDrive\Documents\lecture video to text"
.\run_app.bat
```

Your system should now process videos correctly!
