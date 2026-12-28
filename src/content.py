"""EDIT THIS FILE to change links, feature cards and the roadmap.
Then run:  python3 build.py
"""

SITE_URL = "https://www.lounge.run.place"
YEAR = "2026"

# App address: leave empty until confirmed. While empty, "Sign In" and
# "Get Started" lead to get-started.html, which says registration isn't open.
APP_SIGN_IN_URL = ""
APP_SIGN_UP_URL = "https://docs.google.com/forms/d/e/1FAIpQLSfpPFkHou2tb_deLwdVKEw17C29ndEgbx3QEqC7tSznqMcQiw/viewform"   # Early Access form for now

SUPPORT_URL = "https://support.lounge.run.place"
SUPPORT_LIVE = False        # set True when the Support site is online
COMMUNITY_URL = "https://community.lounge.run.place"
COMMUNITY_LIVE = False      # set True when the Community site is online

# Status must be "planned", "development" or "released".
# Only change it when progress is confirmed. The roadmap page and the
# badges on feature cards both read from this list.
FEATURES = [
    ("chat", "Direct Messages", "Private conversations, one to one or with a few people you choose.", "development"),
    ("friends", "Friends", "Keep the people you like close, and decide who can send you a request.", "development"),
    ("communities", "Communities", "A home for a club, a class, a game night or any shared interest.", "planned"),
    ("channels", "Channels", "Give each topic its own place so conversations stay easy to follow.", "planned"),
    ("discover", "Discover", "Find communities that match what you enjoy, when you feel like exploring.", "planned"),
    ("profile", "Profiles", "Show who you are, and choose how much you share.", "development"),
    ("events", "Events", "Plan get-togethers and see what is coming up in your communities.", "planned"),
    ("activities", "Activities", "Things to do together, for when you want more than talking.", "planned"),
    ("brush", "Customisation", "Themes and profile touches that make the space feel like yours.", "planned"),
    ("bell", "Notifications", "Hear about what matters to you and quieten what doesn't.", "planned"),
    ("tools", "Community Management", "Roles and moderation tools to help organisers look after their members.", "planned"),
    ("shield", "Safety and Privacy", "Blocking, reporting and clear controls over who can reach you.", "planned"),
]

# Social media links shown in the footer
SOCIAL = [
    ("Facebook", "https://www.facebook.com/profile.php?id=61598184419482"),
    ("Instagram", "https://www.instagram.com/lounge.real/"),
    ("YouTube", "https://www.youtube.com/@LOUNGE-u8n"),
]
