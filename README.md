# 🚀 PM Internship Scheme Matchmaker

Finding the perfect internship shouldn't be harder than the internship itself! Welcome to the **PM Internship Scheme Matchmaker**, where we use "science" (okay, just some really cool math) to pair you with your dream career move.

Created for **SIH (Smart India Hackathon)**, this platform is designed to cut through the noise and get you straight to the opportunities that actually fit your vibe.

---

## ✨ Features

- **🔐 Secure Gatekeeping**: Robust (well, Flask-based) authentication. Register, log in, and keep your profile safe.
- **🎯 The Magic Matcher**: Our proprietary algorithm calculates a "Compatibility Score" based on your skills, sector, and location. No more scrolling through random listings!
- **🏷️ Skill Tags**: Uses [Tagify](https://github.com/yairEO/tagify) for a sleek, modern way to input your superpowers (skills).
- **⚡ Admin God Mode**: Bulk-import hundreds of internships in seconds via CSV. Manual entry is so 2010.

---

## 🛠️ Tech Stack

- **Backend**: [Flask](https://flask.palletsprojects.com/) (The lean, mean, Python machine)
- **Database**: [SQLite](https://www.sqlite.org/) with [SQLAlchemy](https://www.sqlalchemy.org/) (Surgical precision data handling)
- **Frontend**: HTML5, CSS3, and some sprinkled JS magic.
- **Styling**: Minimalist Apple-inspired UI + [FontAwesome](https://fontawesome.com/) icons.

---

## 🚀 Quick Start

Ready to find some internships? Follow these steps:

1. **Clone the vibes**:
   ```bash
   git clone https://github.com/Fellarity/SIH.git
   cd SIH
   ```

2. **Setup the environment**:
   ```bash
   # Create a virtual environment
   python -m venv venv
   # Activate it (Linux/macOS)
   source venv/bin/activate
   # Activate it (Windows)
   # venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Ignite the engines**:
   ```bash
   python app.py
   ```

5. **Profit**: Open `http://127.0.0.1:5000` in your browser.

---

## 🧪 How the "Magic Score" Works

We don't just guess. We calculate:
- **Skills Match**: +10 points for every skill you share with the listing.
- **Sector Match**: +5 points if you're in the same industry.
- **Location Match**: +3 points if it's in your backyard.

Top 5 matches are served to you on a silver platter!

---

## 📂 CSV Bulk Upload Format

Admin users can upload a CSV with the following headers:
`title, sector, location, skills`

Example:
`Software Engineer, IT, Delhi, Python, Flask, SQL`

---

## 🤝 Contributing

Got an idea to make the matching even better? Fork it, hack it, and send a PR!

**Happy Interning!** 🎓✨
