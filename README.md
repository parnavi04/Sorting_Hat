#  Harry Potter AR Sorting Hat Experience

An interactive **Augmented Reality Sorting Hat experience** inspired by the Harry Potter universe.
The application uses **real-time face tracking**, **animated AR overlays**, **dynamic personality-based questions**, and **cinematic audio-visual effects** to sort users into Hogwarts houses.

Built entirely in **Python**, this project focuses on **computer vision, UX design, and system logic**, rather than static quizzes.

---

##  Features

* 🎥 **Real-time webcam feed** using OpenCV
* 🎩 **AR Sorting Hat overlay** that follows head movement
* 🧠 **Dynamic, modular question engine** (questions change on replay)
* 🔄 **Replayable Sorting Ceremony** with fresh questions each time
* 🎧 **Sound design** (thinking ambience + reveal sound)
* 🏠 **House-specific reveal effects** (color overlay + crest)
* 📸 **User-controlled photo saving** (press `S` to save result)
* 🔁 **Replay option** (press `R` to re-sort)
* 💻 **Offline-first** (no external APIs required)

---

##  Tech Stack

* **Python 3**
* **OpenCV** – camera handling & rendering
* **MediaPipe** – real-time face detection
* **Pygame** – audio playback
* **NumPy** – numerical operations

---

##  System Design Highlights

* **Modular Question Pools**
  Questions are grouped by personality traits (courage, logic, values, ambition).
  Each sorting session randomly samples from different pools, making outcomes less predictable.

* **State-driven Architecture**
  Clear separation between:

  * Quiz state
  * Thinking phase
  * Reveal phase
  * Replay/reset logic

* **Canon-inspired Logic**
  The Sorting Hat does not rely on rigid scoring alone;
  small randomness (“Hat Bias”) is introduced to simulate hesitation and ambiguity.

---

##  Controls

| Key               | Action                   |
| ----------------- | ------------------------ |
| **A / B / C / D** | Select quiz option       |
| **S**             | Save result image        |
| **R**             | Restart sorting ceremony |
| **ESC**           | Exit application         |

---

##  Project Structure

```
sorting-hat-ar/
│
├── app.py
├── assets/
│   ├── sorting_hat.png
│   ├── gryffindor.png
│   ├── slytherin.png
│   ├── ravenclaw.png
│   ├── hufflepuff.png
│   ├── thinking.wav
│   └── reveal.wav
└── README.md
```

---

##  How to Run Locally

### Install dependencies

```bash
pip install opencv-python mediapipe numpy pygame
```

###  Run the application

```bash
python app.py
```

> Make sure your webcam is accessible and the `assets/` folder is correctly placed.

---

##  Output

* The final sorting result can be saved as an image:

  ```
  sorting_result_Gryffindor.png
  ```
* The saved image includes:

  * AR Sorting Hat
  * House color overlay
  * House crest
  * House name

---

##  Future Enhancements (Optional)

* Web-based version using Flask/WebRTC
* Fullscreen toggle
* User name stamping on saved images
* Animated crest transitions
* AI-generated question mode (experimental)

---

##  Why This Project?

This project was built to explore:

* Real-time computer vision
* Human-centered UX design
* Interactive system state management
* Creative application of AR concepts

Rather than relying on APIs, the focus was on **building the logic and experience from scratch**.

---

##  Disclaimer

This is a **fan-made project** inspired by the Harry Potter universe.
No copyrighted assets are used for commercial purposes.

---

##  Final Note

If you enjoyed this project:

*  Star the repository
*  Check the demo video
*  Try re-sorting — the hat may change its mind


<img width="1622" height="825" alt="image" src="https://github.com/user-attachments/assets/039e59d0-62b8-460b-84b2-f7a013733334" />


<img width="1496" height="766" alt="image" src="https://github.com/user-attachments/assets/d51715b8-4d53-4a92-9725-6ba30b65bd27" />

