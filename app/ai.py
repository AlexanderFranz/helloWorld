import datetime
import os


def generate_reply(message: str) -> str:
    tone = os.getenv("AI_TONE", "freundlich")
    now = datetime.datetime.now().strftime("%H:%M")
    hints = [
        "Schreibe mir dein Ziel, z. B. 'Roadmap', 'Marketingplan' oder 'MVP'.",
        "Sag mir, welche Branche oder Zielgruppe du im Blick hast.",
        "Gib mir ein gewünschtes Format: Stichpunkte, Tabelle oder Schritt-für-Schritt.",
    ]
    response = (
        f"({tone.capitalize()}er Modus, {now} Uhr)\n"
        f"Danke! Ich helfe dir gern. Du hast geschrieben: '{message}'.\n\n"
        "Hier sind drei nächste Schritte, damit ich deine Idee ausarbeiten kann:\n"
        f"1) {hints[0]}\n"
        f"2) {hints[1]}\n"
        f"3) {hints[2]}\n\n"
        "Wenn du magst, kann ich dir direkt eine erste Mini-Roadmap erstellen."
    )
    return response
