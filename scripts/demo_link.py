"""Print the Cal.com booking link for a tracker contact and sequence step."""
import argparse
import re
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit


def booking_link(base_url, contact_id, step):
    url = urlsplit(base_url)
    if url.scheme != "https" or url.hostname != "cal.com" or not url.path.strip("/"):
        raise ValueError("Use the HTTPS Cal.com event URL")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", contact_id):
        raise ValueError("Use an opaque tracker ID without personal information")
    params = dict(parse_qsl(url.query, keep_blank_values=True))
    params.update(utm_source="constants_outbound", utm_medium="email",
                  utm_campaign="demo", utm_content=contact_id, utm_term=step)
    return urlunsplit(url._replace(query=urlencode(params)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("event_url")
    parser.add_argument("contact_id")
    parser.add_argument("step", choices=["E1", "E2", "E3", "reply"])
    args = parser.parse_args()
    print(booking_link(args.event_url, args.contact_id, args.step))
