"""Fake, illustrative data for the demo fleet.

All content here is invented for a made-up company, **Acme Robotics** (a
fictional maker of warehouse robots). Nothing in this file is real business
data — no real prospects, no real products, no real strategy.
"""

# --- content_writer: blog topics -------------------------------------------
BLOG_TOPICS = [
    "How Acme Robotics keeps warehouse floor robots charged during peak season",
    "Three signs your fulfillment center is ready for autonomous pallet movers",
    "A field guide to safe human-robot zones on the warehouse floor",
]

# --- doc_summarizer: a batch of docs sharing ONE long system prompt --------
# The point is that the same long instruction preamble is re-sent per call.
DOCS = [
    (
        "onboarding-guide",
        "Acme Robotics warehouse robots ship in a locked transit mode. On "
        "arrival, scan the base QR code, pair the controller over Bluetooth, "
        "and run the 90-second calibration walk before assigning any routes. "
        "Robots refuse route assignment until calibration passes twice.",
    ),
    (
        "maintenance-checklist",
        "Weekly: inspect wheel treads for debris, verify LIDAR lens is clean, "
        "confirm the emergency-stop bumper springs back. Monthly: recharge the "
        "backup cell, update firmware over the depot Wi-Fi, and export the "
        "fault log for the fleet dashboard.",
    ),
    (
        "safety-policy",
        "Humans always have right of way in shared aisles. Robots must slow to "
        "0.3 m/s within two meters of a person and hold position if a person "
        "is directly ahead. All incidents are logged and reviewed weekly by "
        "the floor safety lead.",
    ),
]

# --- ticket_classifier: support tickets, all classified via ONE call shape --
TICKETS = [
    "Robot A-14 stopped mid-aisle and won't accept new routes after a firmware update.",
    "How do I add a second charging dock to the depot map?",
    "The floor dashboard shows a fault log but the robot seems to run fine.",
    "Requesting a refund — the pallet mover we ordered arrived with a cracked bumper.",
    "Can Acme Robotics units run overnight without a human supervisor on site?",
]

TICKET_CATEGORIES = ["bug", "how-to", "billing", "safety", "other"]

# --- research_assistant: a tiny local 'knowledge base' for its search tool --
KB = {
    "battery": "Acme warehouse robots use a swappable 48V LiFePO4 cell rated for "
    "8 hours of continuous route work; a hot-swap takes under a minute.",
    "safety": "Acme robots cap speed at 0.3 m/s near people and yield right of "
    "way to humans in all shared aisles.",
    "calibration": "New robots run a 90-second calibration walk and must pass it "
    "twice before accepting any route assignment.",
}
