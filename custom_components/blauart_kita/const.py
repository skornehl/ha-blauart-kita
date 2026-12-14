"""Constants for the BlauArt Kita-Verpflegung integration."""
from __future__ import annotations

DOMAIN = "blauart_kita"

CONF_CUSTOMER_NUMBER = "customer_number"
CONF_PASSWORD = "password"

# Option: deregister every day that shows up in the portal for the first
# time (see coordinator.BlauArtCoordinator._async_handle_new_days).
CONF_AUTO_DEREGISTER = "auto_deregister"
DEFAULT_AUTO_DEREGISTER = False

# Per config entry, under .storage/: the dates the integration has seen so
# far, so a restart doesn't make every visible day "new" again.
STORAGE_VERSION = 1

DEFAULT_SCAN_INTERVAL_SECONDS = 6 * 60 * 60  # 6h - the menu/plan changes at
# most a few times a day (new month unlocked, occasional edits), no need to
# poll more aggressively than that.

# After a failed poll, try again this soon instead of waiting the full
# interval: a short outage (e.g. the router reconnecting at night) would
# otherwise leave every day unavailable for up to 6 hours.
RETRY_INTERVAL_SECONDS = 10 * 60

# The portal shows exactly three tabs: previous, current, and next calendar
# month relative to whenever it's loaded - not configurable, just how the
# site itself works (see BlauArtClient.async_get_plan).
CALENDAR_TABS = 3

# How many upcoming days the "feed" of attendance switches covers (today +
# the next N-1 days) - a scrollable list a child can actually use, not the
# full ~90-day portal window. 14 days = roughly the current + next portal
# unlock, still short enough to not need scrolling forever.
FEED_DAYS = 14

GERMAN_WEEKDAYS = [
    "Montag",
    "Dienstag",
    "Mittwoch",
    "Donnerstag",
    "Freitag",
    "Samstag",
    "Sonntag",
]
