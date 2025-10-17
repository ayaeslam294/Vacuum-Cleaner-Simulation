
## 🧹 Vacuum Cleaner Simulation

### 📖 Description

This project simulates a **simple vacuum cleaner robot** moving inside a 2D environment.
The environment is represented by a grid, where:

* `'D'` means a **dirty spot** that needs cleaning.
* `'-'` means a **clean spot**.
* `'V'` represents the **vacuum cleaner's current position**.

The vacuum cleaner moves randomly in available directions and continues cleaning until all dirty spots are gone.

---

### 🧩 Features

* Simulates random movement of a vacuum cleaner.
* Continuously updates the environment in the console.
* Stops automatically when all dirty spots are cleaned.
* Simple and easy-to-understand implementation using Python.

---

### 🛠️ Technologies Used

* **Python 3**
* **time** (for animation delay)
* **random** (for random direction choice)

---

### 🧠 How It Works

1. The environment (grid) is initialized with clean and dirty spots.
2. The vacuum starts at position `(0, 0)`.
3. It checks for available moves (up, down, left, right).
4. It moves in a random direction and cleans as it goes.
5. The simulation ends once all dirty spots are cleaned.

---

### 🖥️ How to Run

1. Clone the repository or download the file:

   ```bash
   git clone https://github.com/<your-username>/vacuum-cleaner-simulation.git
   ```
2. Open the project in **Visual Studio Code**.
3. Make sure you have **Python** installed (version 3.8 or higher).
4. Run the file:

   ```bash
   python vacuum_cleaner.py
   ```

---

### 📸 Example Output

```
V D -
- D -

V - -
- D -

- - -
V D -

All spots are cleaned
```

---

### 🧾 Future Improvements

* Add smarter movement (like using AI or pathfinding).
* Add obstacles and limited visibility.
* Add a scoring or energy system.

---

### 👩‍💻 Author

**Aya Eslam**
📍 Egyptian Chinese University — Faculty of Computers and Information
💡 Passionate about creative technology and intelligent systems.
