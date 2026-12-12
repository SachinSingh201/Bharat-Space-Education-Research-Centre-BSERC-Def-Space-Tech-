# Project 15: One-Minute Reel Cut (Section D – Video, Skills and Design)
**Difficulty:** Tough | **Type:** Python + FFmpeg Video Processing Pipeline
**BSERC GenAI Internship – Week 2**

---

## 1. Project Overview & Vision
Recording a 5-minute raw video of yourself often results in good ideas buried beneath awkward pauses, filler words (*"um"*, *"basically"*), and false starts. Manually slicing clips, reframing for vertical video, and typing captions can consume hours.
**One-Minute Reel Cut** is an automated video editing pipeline where you provide a raw talking-head video and receive a dynamic, punchy, 60-second vertical 9:16 reel with filler words trimmed, face kept centered, and karaoke-style burned-in captions.

> **Ethical & Safety Rule:** *Use only video footage you filmed yourself.*

---

## 2. Core Functional Requirements
1. **Silence & Hesitation Removal:**
   - Detects silence intervals (>0.4s) via FFmpeg's `silencedetect` audio filter.
   - Detects filler words (*"umm"*, *"so basically"*, *"like"*) from timestamped speech transcripts and generates cut lists.
2. **Smart 9:16 Vertical Reframing:**
   - Automatically crops landscape (16:9) or custom footage to vertical (9:16 / 1080x1920) while keeping the speaker's face centered using computer vision (OpenCV face cascade or MediaPipe).
3. **Burned-In Dynamic Karaoke Subtitles:**
   - Generates stylized ASS/SRT subtitles with active word-level highlight colors that synchronize with spoken words.
4. **Title Card & Audio Fades:**
   - Adds an engaging opening 2-second title card and applies smooth audio crossfades at cut boundaries to prevent audio popping.
5. **Interactive Edit Decision List (EDL) Preview:**
   - Generates a visual timeline representation (red = retained, hatched = cut) so the user can inspect or override cuts before triggering the final FFmpeg render.

---

## 3. Security & Resource Protection Architecture

### 3.1 Command Injection Defenses in Subprocess Execution
- **Vulnerability:** Passing unsanitized filenames or options to `shell=True` can allow arbitrary OS command execution (`video.mp4; rm -rf /`).
- **Defensive Implementation:**
  - Execute FFmpeg strictly through array argument lists:
    ```python
    subprocess.run([
        "ffmpeg", "-y", "-i", input_path,
        "-vf", filter_graph,
        "-c:v", "libx264", "-c:a", "aac",
        output_path
    ], shell=False, check=True)
    ```
  - Filenames are sanitized and restricted to safe alphanumeric characters.

### 3.2 Resource Bounds & Timeout Protection
- Clamp video processing to max input duration (e.g. 10 minutes) and enforce a subprocess execution timeout (e.g., 300 seconds) to prevent CPU/memory exhaustion denial of service.

---

## 4. Verification & "Done When" Checklist
- [ ] **Strict Duration Cap:** The final rendered reel is strictly 60 seconds or shorter.
- [ ] **Caption Accuracy:** Subtitles match spoken words accurately across a manual spot-check of 20 lines.
- [ ] **Natural Sentence Transitions:** Audio crossfading ensures no mid-word cuts or jarring audio pops.
- [ ] **Mobile Playback:** The output vertical video plays cleanly without codec errors on a smartphone.

