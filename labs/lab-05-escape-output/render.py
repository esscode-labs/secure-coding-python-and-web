"""Lab 5: encode at the output, by context (fictional brand Juniper Row Bookings).

render_title(title) returns an HTML list item for a booking title typed by a member:  <li class="title">TEXT</li>
  - TEXT is the title encoded for an HTML text context: the characters < > & " ' become harmless entities.
render_link(label, url) returns an anchor:  <a href="URL">LABEL</a>
  - LABEL is encoded as above.
  - URL is encoded for an attribute value, and its scheme is checked: only http, https or a local path (starts with a
    single "/") is allowed. Anything else (javascript:, data:, a value with a quote) becomes "#".
guard(title_fn, link_fn): return True when both functions are safe against PAYLOAD_*, False when any payload survives
  as live markup. It must return False for the originals below and True for correct fixes.
"""

PAYLOAD_TITLE = "<script>alert(1)</script>"
PAYLOAD_ATTR = 'x" onmouseover="alert(1)'
PAYLOAD_SCHEME = "javascript:alert(1)"


def render_title(title):
    # The generated original, still vulnerable. Fix it.
    return '<li class="title">' + title + "</li>"


def render_link(label, url):
    # The generated original, still vulnerable. Fix it.
    return '<a href="' + url + '">' + label + "</a>"


def guard(title_fn, link_fn):
    # TODO: return False when a payload comes out as live markup (a raw <script, a raw quote that closes the attribute,
    # or a javascript: link); True when all three are neutralised
    return True
