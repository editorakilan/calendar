"""Crisp inline SVG icons and transparent PNG deity/festival artwork for 2027 Tamil Monthly Calendar."""
import base64
import pathlib

ASSETS_DIR = pathlib.Path(__file__).parent / "assets"

def _load_b64(name):
    p = ASSETS_DIR / f"{name}.png"
    if p.exists():
        return "data:image/png;base64," + base64.b64encode(p.read_bytes()).decode("ascii")
    return ""

ART_DATA = {
    k: _load_b64(k)
    for k in ["nandi", "shiva", "murugan", "ganesha", "perumal", "krishna", "lakshmi", "pongal", "lamp"]
}

def _svg(body, size=12, vb="0 0 24 24", cls="ev-svg"):
    return (
        f'<svg class="{cls}" width="{size}" height="{size}" viewBox="{vb}" '
        f'xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{body}</svg>'
    )

# Classic Wedding Mangalsutra / Thirumangalyam icon (Valarpirai & Theipirai) + Pandal alias
SVG_MANGALSUTRA_VALAR = lambda s=13: _svg(
    '<path d="M3 5 Q12 16 21 5" fill="none" stroke="#D97706" stroke-width="1.9" stroke-linecap="round"/>'
    '<circle cx="6.2" cy="8.6" r="1.1" fill="#F59E0B"/><circle cx="17.8" cy="8.6" r="1.1" fill="#F59E0B"/>'
    '<circle cx="9.2" cy="13.5" r="1.5" fill="#FBBF24" stroke="#15803D" stroke-width="0.9"/>'
    '<circle cx="14.8" cy="13.5" r="1.5" fill="#FBBF24" stroke="#15803D" stroke-width="0.9"/>'
    '<path d="M10.1 13.0 h3.8 l0.9 6.2 Q12 21.6 9.2 19.2 Z" fill="#FBBF24" stroke="#15803D" stroke-width="1.15" stroke-linejoin="round"/>'
    '<circle cx="12" cy="16.7" r="1.15" fill="#DC2626"/>',
    s,
    cls="ev-svg"
)

SVG_MANGALSUTRA_THEI = lambda s=13: _svg(
    '<path d="M3 5 Q12 16 21 5" fill="none" stroke="#B45309" stroke-width="1.9" stroke-linecap="round"/>'
    '<circle cx="6.2" cy="8.6" r="1.1" fill="#EA580C"/><circle cx="17.8" cy="8.6" r="1.1" fill="#EA580C"/>'
    '<circle cx="9.2" cy="13.5" r="1.5" fill="#FDE047" stroke="#9A3412" stroke-width="0.9"/>'
    '<circle cx="14.8" cy="13.5" r="1.5" fill="#FDE047" stroke="#9A3412" stroke-width="0.9"/>'
    '<path d="M10.1 13.0 h3.8 l0.9 6.2 Q12 21.6 9.2 19.2 Z" fill="#F59E0B" stroke="#9A3412" stroke-width="1.15" stroke-linejoin="round"/>'
    '<circle cx="12" cy="16.7" r="1.15" fill="#BE185D"/>',
    s,
    cls="ev-svg"
)

SVG_PANDAL_VALAR = SVG_MANGALSUTRA_VALAR
SVG_PANDAL_THEI = SVG_MANGALSUTRA_THEI

SVG_HNY_2027 = lambda: (
    '<svg class="cell-art-svg" viewBox="0 0 76 48" width="42" height="27" xmlns="http://www.w3.org/2000/svg">'
    '<circle cx="12" cy="10" r="1.5" fill="#F59E0B"/><circle cx="64" cy="9" r="1.5" fill="#EC4899"/>'
    '<circle cx="8" cy="34" r="1.3" fill="#0284C7"/><circle cx="68" cy="34" r="1.3" fill="#16A34A"/>'
    '<path d="M18 6l2 5M58 6l-2 5M38 2v4" stroke="#F59E0B" stroke-width="1.6" stroke-linecap="round"/>'
    '<text x="38" y="19" text-anchor="middle" font-size="11" font-weight="800" fill="#DC2626" font-family="Segoe UI, sans-serif">Happy</text>'
    '<text x="38" y="30" text-anchor="middle" font-size="10" font-weight="800" fill="#D97706" font-family="Segoe UI, sans-serif">New Year</text>'
    '<rect x="17" y="33" width="42" height="12" rx="3" fill="#1E3A8A"/>'
    '<text x="38" y="42.5" text-anchor="middle" font-size="9.5" font-weight="800" fill="#FDE047" font-family="Segoe UI, sans-serif">2027</text>'
    '</svg>'
)

# Festival & Event SVGs
SVG_PONGAL = lambda s=13: _svg(
    '<path d="M5 10h14c0 5-2.5 9-7 9s-7-4-7-9z" fill="#B45309" stroke="#78350F" stroke-width="1.2"/>'
    '<path d="M7 10c1-2.5 3-3 5-2 2-1 4-.5 5 2" fill="#FEF3C7" stroke="#F59E0B" stroke-width="1"/>'
    '<path d="M12 4c-1 1.5-1 3 0 4M9 5c-.7 1.2-.5 2.4.3 3M15 5c.7 1.2.5 2.4-.3 3" stroke="#F59E0B" stroke-width="1.4" stroke-linecap="round" fill="none"/>'
    '<path d="M3 19l2-14M21 19l-2-14" stroke="#15803D" stroke-width="1.5" stroke-linecap="round"/>',
    s
)

SVG_BONFIRE = lambda s=13: _svg(
    '<path d="M12 2c2 3 5 5.5 5 9.5a5 5 0 0 1-10 0c0-2.5 1.5-4.5 2.5-6 .2 1.8 1.2 2.5 2 2.5C11 6 11.5 4 12 2z" fill="#EA580C" stroke="#9A3412" stroke-width="1"/>'
    '<path d="M12 9c1 1.5 2 2.5 2 4.2a2 2 0 0 1-4 0c0-1.2.8-2.2 2-4.2z" fill="#FDE047"/>'
    '<path d="M6 20l12-2M6 18l12 2" stroke="#78350F" stroke-width="1.8" stroke-linecap="round"/>',
    s
)

SVG_COW = lambda s=13: _svg(
    '<path d="M6 6c-2-1-3-3-2-4 1.5 1 2.8 2 3.5 3h9c.7-1 2-2 3.5-3 1 1 0 3-2 4l-1 5c0 4-2 7-5 7s-5-3-5-7L6 6z" fill="#FDE68A" stroke="#92400E" stroke-width="1.3"/>'
    '<circle cx="9.5" cy="10.5" r="1" fill="#451A03"/><circle cx="14.5" cy="10.5" r="1" fill="#451A03"/>'
    '<ellipse cx="12" cy="15" rx="3" ry="2" fill="#FCA5A5" stroke="#92400E" stroke-width="0.9"/>'
    '<path d="M12 7v2" stroke="#DC2626" stroke-width="1.4" stroke-linecap="round"/>',
    s
)

SVG_VEL = lambda s=13: _svg(
    '<path d="M12 2l4 6c0 2.5-1.8 4-4 4s-4-1.5-4-4l4-6z" fill="#D97706" stroke="#78350F" stroke-width="1.2"/>'
    '<path d="M12 12v10M9 14h6" stroke="#78350F" stroke-width="1.8" stroke-linecap="round"/>'
    '<circle cx="12" cy="7.5" r="1" fill="#FEF3C7"/>',
    s
)

SVG_TRISHUL = lambda s=13: _svg(
    '<path d="M12 2v20M7 6c0 4 2 6 5 6s5-2 5-6" fill="none" stroke="#6D28D9" stroke-width="1.8" stroke-linecap="round"/>'
    '<path d="M7 6l-1.5 2M17 6l1.5 2M12 2l-1.5 2.5M12 2l1.5 2.5" stroke="#6D28D9" stroke-width="1.4" stroke-linecap="round"/>'
    '<path d="M9 15h6" stroke="#D97706" stroke-width="1.6" stroke-linecap="round"/>',
    s
)

SVG_KALASH = lambda s=13: _svg(
    '<path d="M7 11c-2 2-2 6 0 8 1.5 1.5 8.5 1.5 10 0 2-2 2-6 0-8H7z" fill="#D97706" stroke="#78350F" stroke-width="1.2"/>'
    '<circle cx="12" cy="8.5" r="2.8" fill="#92400E"/>'
    '<path d="M7 11c-2-2-3-3-4-2.5M17 11c2-2 3-3 4-2.5M9 9c-1-2.5-.5-4.5.5-5.5M15 9c1-2.5.5-4.5-.5-5.5M12 6V2" stroke="#15803D" stroke-width="1.5" stroke-linecap="round" fill="none"/>',
    s
)

SVG_LAMP = lambda s=13: _svg(
    '<path d="M12 3c1.8 2.2 2.5 4.2 1.5 6-.5.9-2.5.9-3 0-1-1.8-.3-3.8 1.5-6z" fill="#F97316" stroke="#C2410C" stroke-width="0.9"/>'
    '<path d="M12 5.5c.7 1 1 2 .5 2.8-.2.4-.8.4-1 0-.5-.8-.2-1.8.5-2.8z" fill="#FEF08A"/>'
    '<path d="M4 13h16l-2.5 5h-11L4 13z" fill="#B45309" stroke="#78350F" stroke-width="1.2"/>'
    '<path d="M7 20h10" stroke="#78350F" stroke-width="1.8" stroke-linecap="round"/>',
    s
)

SVG_GANESHA = lambda s=13: _svg(
    '<circle cx="12" cy="11" r="6" fill="#FDBA74" stroke="#9A3412" stroke-width="1.2"/>'
    '<path d="M6 9c-2 0-3 2-2.5 4.5.4 1.5 2 2 2.5 1.5M18 9c2 0 3 2 2.5 4.5-.4 1.5-2 2-2.5 1.5" fill="#FDBA74" stroke="#9A3412" stroke-width="1.1"/>'
    '<path d="M12 12c0 3 1.5 5 3.5 5 .8 0 1-.8.5-1.3" fill="none" stroke="#9A3412" stroke-width="1.7" stroke-linecap="round"/>'
    '<circle cx="10" cy="9.5" r="0.8" fill="#451A03"/><circle cx="14" cy="9.5" r="0.8" fill="#451A03"/>'
    '<path d="M10 4l2-2 2 2z" fill="#DC2626"/>',
    s
)

SVG_FLUTE = lambda s=13: _svg(
    '<path d="M3 16L19 7" stroke="#B45309" stroke-width="2.6" stroke-linecap="round"/>'
    '<circle cx="8" cy="13.2" r="0.8" fill="#FEF3C7"/><circle cx="11" cy="11.5" r="0.8" fill="#FEF3C7"/><circle cx="14" cy="9.8" r="0.8" fill="#FEF3C7"/>'
    '<path d="M16 4c2.5-1 5 0 5.5 2.5.4 2-1.5 3.5-3.5 3-1.5-.3-2.5-2-2-5.5z" fill="#0284C7" stroke="#065F46" stroke-width="1"/>'
    '<circle cx="18.8" cy="6.6" r="1.1" fill="#FDE047"/>',
    s
)

SVG_NAMAM = lambda s=13: _svg(
    '<path d="M6 5v9c0 3 2.5 5 6 5s6-2 6-5V5" fill="none" stroke="#1E3A8A" stroke-width="2.4" stroke-linecap="round"/>'
    '<path d="M12 5v12" stroke="#DC2626" stroke-width="2.2" stroke-linecap="round"/>',
    s
)

SVG_LOTUS = lambda s=13: _svg(
    '<path d="M12 4c2 3 2.5 6.5 0 9.5-2.5-3-2-6.5 0-9.5z" fill="#EC4899" stroke="#9D174D" stroke-width="1"/>'
    '<path d="M12 13.5c-3-1-5.5-3.5-6-7 3 0 5 2 6 7zM12 13.5c3-1 5.5-3.5 6-7-3 0-5 2-6 7z" fill="#F472B6" stroke="#9D174D" stroke-width="1"/>'
    '<path d="M4 15c2 2 5 3 8 3s6-1 8-3c-2.5-1-5.5-1-8 0-2.5-1-5.5-1-8 0z" fill="#16A34A"/>',
    s
)

SVG_FLAG = lambda s=13: _svg(
    '<rect x="4" y="4" width="16" height="4" fill="#FF9933"/>'
    '<rect x="4" y="8" width="16" height="4" fill="#FFFFFF"/>'
    '<rect x="4" y="12" width="16" height="4" fill="#138808"/>'
    '<circle cx="12" cy="10" r="1.6" fill="none" stroke="#000080" stroke-width="1"/>'
    '<path d="M4 3v18" stroke="#334155" stroke-width="1.6" stroke-linecap="round"/>',
    s
)

SVG_ISLAM = lambda s=13: _svg(
    '<path d="M14.5 4.5A7.5 7.5 0 1 0 19.5 16a6 6 0 1 1-5-11.5z" fill="#047857" stroke="#064E3B" stroke-width="1"/>'
    '<polygon points="17,6 17.7,7.8 19.6,7.8 18.1,8.9 18.7,10.7 17,9.6 15.3,10.7 15.9,8.9 14.4,7.8 16.3,7.8" fill="#047857"/>',
    s
)

SVG_CROSS = lambda s=13: _svg(
    '<path d="M12 3v18M7 9h10" stroke="#7C2D12" stroke-width="2.6" stroke-linecap="round"/>',
    s
)

SVG_XMAS = lambda s=13: _svg(
    '<polygon points="12,3 6,11 9,11 5,17 19,17 15,11 18,11" fill="#15803D" stroke="#14532D" stroke-width="1"/>'
    '<rect x="10.5" y="17" width="3" height="4" fill="#78350F"/>'
    '<circle cx="12" cy="3" r="1.4" fill="#FACC15"/>',
    s
)

SVG_SUN = lambda s=13: _svg(
    '<circle cx="12" cy="12" r="4.8" fill="#F59E0B" stroke="#B45309" stroke-width="1.1"/>'
    '<path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1" stroke="#EA580C" stroke-width="1.6" stroke-linecap="round"/>',
    s
)

SVG_RIVER = lambda s=13: _svg(
    '<path d="M3 10c2.5-2 4.5-2 7 0s4.5 2 7 0c1.5-1 3-1.2 4-.5" fill="none" stroke="#0284C7" stroke-width="2" stroke-linecap="round"/>'
    '<path d="M3 15c2.5-2 4.5-2 7 0s4.5 2 7 0c1.5-1 3-1.2 4-.5" fill="none" stroke="#0369A1" stroke-width="2" stroke-linecap="round"/>'
    '<circle cx="12" cy="6" r="2" fill="#F59E0B"/>',
    s
)

SVG_BOOKS = lambda s=13: _svg(
    '<path d="M4 6c3-1 6 0 8 1.5C14 6 17 5 20 6v12c-3-1-6 0-8 1.5-2-1.5-5-2.5-8-1.5V6z" fill="#FEF3C7" stroke="#B45309" stroke-width="1.3"/>'
    '<path d="M12 7.5v12" stroke="#B45309" stroke-width="1.3"/>',
    s
)

SVG_BOW = lambda s=13: _svg(
    '<path d="M7 4c6 2 8 14 0 16" fill="none" stroke="#B45309" stroke-width="1.8" stroke-linecap="round"/>'
    '<line x1="7" y1="4" x2="7" y2="20" stroke="#78350F" stroke-width="1"/>'
    '<path d="M4 12h15M16 9.5L19.5 12 16 14.5" fill="none" stroke="#DC2626" stroke-width="1.6" stroke-linecap="round"/>',
    s
)

SVG_COIN = lambda s=13: _svg(
    '<circle cx="12" cy="12" r="8" fill="#FACC15" stroke="#B45309" stroke-width="1.4"/>'
    '<circle cx="12" cy="12" r="5" fill="none" stroke="#92400E" stroke-width="1" stroke-dasharray="2 1"/>'
    '<path d="M12 9v6M10 11h4" stroke="#92400E" stroke-width="1.4" stroke-linecap="round"/>',
    s
)

SVG_STAR = lambda s=13: _svg(
    '<polygon points="12,2 14.9,8.6 22,9.3 16.6,14 18.2,21 12,17.3 5.8,21 7.4,14 2,9.3 9.1,8.6" fill="#F59E0B" stroke="#B45309" stroke-width="1.1"/>',
    s
)

SVG_AMAVASAI = lambda s=11: _svg(
    '<circle cx="12" cy="12" r="9.2" fill="#0F172A" stroke="#475569" stroke-width="1.6"/>'
    '<path d="M15.2 6.2a6.4 6.4 0 0 1 0 11.6" fill="none" stroke="#94A3B8" stroke-width="1.15" stroke-linecap="round"/>',
    s
)

SVG_POURNAMI = lambda s=11: _svg(
    '<circle cx="12" cy="12" r="9.6" fill="#FDE047" stroke="#D97706" stroke-width="1.7"/>'
    '<circle cx="12" cy="12" r="7.2" fill="#FEF08A"/>'
    '<circle cx="9.8" cy="9.6" r="1.4" fill="#FACC15" opacity="0.65"/>'
    '<circle cx="14.5" cy="13.8" r="1.0" fill="#FACC15" opacity="0.65"/>',
    s
)

SVG_CHANDRA_DARISANAM = lambda s=12: _svg(
    '<path d="M15.5 4.2a7.8 7.8 0 1 0 4.5 13.8 6.4 6.4 0 0 1-4.5-13.8z" fill="#FDE047" stroke="#B45309" stroke-width="1.25" stroke-linejoin="round"/>'
    '<polygon points="17.5,6.5 18.2,8.1 19.9,8.3 18.6,9.4 19,11.1 17.5,10.2 16,11.1 16.4,9.4 15.1,8.3 16.8,8.1" fill="#F59E0B"/>',
    s
)

SVG_MUH_V = lambda s=11: _svg(
    '<circle cx="12" cy="12" r="3" fill="#B45309"/>'
    '<circle cx="12" cy="5.5" r="2.6" fill="#F59E0B"/><circle cx="12" cy="18.5" r="2.6" fill="#F59E0B"/>'
    '<circle cx="5.5" cy="12" r="2.6" fill="#F59E0B"/><circle cx="18.5" cy="12" r="2.6" fill="#F59E0B"/>'
    '<circle cx="7.4" cy="7.4" r="2.2" fill="#FBBF24"/><circle cx="16.6" cy="16.6" r="2.2" fill="#FBBF24"/>'
    '<circle cx="16.6" cy="7.4" r="2.2" fill="#FBBF24"/><circle cx="7.4" cy="16.6" r="2.2" fill="#FBBF24"/>',
    s
)

SVG_MUH_T = lambda s=11: _svg(
    '<circle cx="12" cy="12" r="3" fill="#9A3412"/>'
    '<circle cx="12" cy="6" r="2.4" fill="#FB923C"/><circle cx="12" cy="18" r="2.4" fill="#FB923C"/>'
    '<circle cx="6" cy="12" r="2.4" fill="#FB923C"/><circle cx="18" cy="12" r="2.4" fill="#FB923C"/>',
    s
)

SVG_VAASTU = lambda s=11: _svg(
    '<path d="M3 11l9-7 9 7v9H3v-9z" fill="#E0F2FE" stroke="#0369A1" stroke-width="1.6"/>'
    '<rect x="9.5" y="13" width="5" height="7" fill="#0284C7"/>',
    s
)

SVG_KARI = lambda s=10: _svg(
    '<polygon points="12,3 21,19 3,19" fill="#475569" stroke="#1E293B" stroke-width="1.4"/>'
    '<path d="M12 9v5M12 16.5v.5" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round"/>',
    s
)

SVG_BANK = lambda s=13: _svg(
    '<path d="M3 9l9-5 9 5H3z" fill="#D97706" stroke="#78350F" stroke-width="1.2"/>'
    '<path d="M6 10v7M10 10v7M14 10v7M18 10v7M3 19h18" stroke="#78350F" stroke-width="1.6" stroke-linecap="round"/>',
    s
)

SVG_GEAR = lambda s=13: _svg(
    '<circle cx="12" cy="12" r="4" fill="none" stroke="#B91C1C" stroke-width="2.2"/>'
    '<path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1" stroke="#B91C1C" stroke-width="2" stroke-linecap="round"/>',
    s
)

SVG_GOPURAM = lambda s=22: _svg(
    '<path d="M4 21h16l-2-5H6l-2 5z" fill="#FDE68A" stroke="#FEF3C7" stroke-width="1"/>'
    '<path d="M6 16l1.5-5h9L18 16H6z" fill="#F59E0B" stroke="#FEF3C7" stroke-width="0.9"/>'
    '<path d="M8 11l1.2-4h5.6L16 11H8z" fill="#FBBF24" stroke="#FEF3C7" stroke-width="0.9"/>'
    '<path d="M9.5 7L12 3l2.5 4h-5z" fill="#FEF08A"/>'
    '<circle cx="12" cy="2" r="1" fill="#FFFFFF"/>',
    s
)

SVG_ECLIPSE = lambda s=11: _svg(
    '<circle cx="11" cy="12" r="6.5" fill="#FDE047" stroke="#B45309" stroke-width="1"/>'
    '<circle cx="14" cy="12" r="6" fill="#312E81"/>',
    s
)

# Personal Memory Event SVGs (Birthday, Anniversary, Celebration, Memorial)
SVG_CAKE = lambda s=14: _svg(
    '<rect x="4" y="13" width="16" height="8" rx="1.5" fill="#F472B6" stroke="#9D174D" stroke-width="1.2"/>'
    '<path d="M4 16c2 1.2 4 1.2 6 0s4-1.2 6 0 2 1 4 0" fill="none" stroke="#FDF2F8" stroke-width="1.3"/>'
    '<rect x="7" y="9" width="10" height="4" rx="1" fill="#FDE68A" stroke="#D97706" stroke-width="1"/>'
    '<line x1="12" y1="6" x2="12" y2="9" stroke="#DC2626" stroke-width="1.5"/>'
    '<circle cx="12" cy="4.5" r="1.4" fill="#F59E0B"/>',
    s
)

SVG_RINGS = lambda s=14: _svg(
    '<circle cx="9.5" cy="14" r="5" fill="none" stroke="#D97706" stroke-width="2"/>'
    '<circle cx="14.5" cy="14" r="5" fill="none" stroke="#B45309" stroke-width="2"/>'
    '<path d="M12 8.5c-1.8-2-4.5-1.2-4.5 1.2 0 1.8 4.5 4.3 4.5 4.3s4.5-2.5 4.5-4.3c0-2.4-2.7-3.2-4.5-1.2z" fill="#EC4899" stroke="#9D174D" stroke-width="0.9"/>',
    s
)

SVG_CONFETTI = lambda s=14: _svg(
    '<polygon points="4,20 9,7 17,15" fill="#F59E0B" stroke="#B45309" stroke-width="1.2"/>'
    '<circle cx="15" cy="6" r="1.4" fill="#EC4899"/><circle cx="19" cy="10" r="1.3" fill="#0284C7"/>'
    '<path d="M12 4l1.5 3M19 5l-2 2" stroke="#16A34A" stroke-width="1.4" stroke-linecap="round"/>',
    s
)

SVG_HEART = lambda s=14: _svg(
    '<path d="M12 20.5S4 15.2 4 9.5A4.5 4.5 0 0 1 12 6.8 4.5 4.5 0 0 1 20 9.5c0 5.7-8 11-8 11z" '
    'fill="#E11D48" stroke="#881337" stroke-width="1.2"/>',
    s
)

SVG_CROWN = lambda s=14: _svg(
    '<path d="M3 18h18l-1.5-9-4.5 4-3-6-3 6-4.5-4L3 18z" fill="#F59E0B" stroke="#92400E" stroke-width="1.2" stroke-linejoin="round"/>'
    '<rect x="4" y="18" width="16" height="2.5" rx="1" fill="#B45309"/>',
    s
)

SVG_FAMILY = lambda s=14: _svg(
    '<circle cx="8" cy="7" r="2.3" fill="#0284C7"/>'
    '<circle cx="16" cy="7.5" r="2.1" fill="#DB2777"/>'
    '<circle cx="12" cy="11" r="1.7" fill="#F59E0B"/>'
    '<path d="M4 19c0-3 2-5 4-5s4 2 4 5M12 19c0-2.6 1.8-4.5 4-4.5s4 1.9 4 4.5" stroke="#334155" stroke-width="1.5" fill="none" stroke-linecap="round"/>',
    s
)

def get_memory_svg(icon_id, category="birthday", size=14):
    key = (icon_id or "").lower()
    if not key or key == "auto":
        key = {"birthday": "cake", "anniversary": "rings", "memorial": "lamp", "celebration": "confetti"}.get(category, "cake")
    mapping = {
        "cake": SVG_CAKE,
        "rings": SVG_RINGS,
        "heart": SVG_HEART,
        "lamp": SVG_LAMP,
        "flower": SVG_LOTUS,
        "lotus": SVG_LOTUS,
        "confetti": SVG_CONFETTI,
        "star": SVG_STAR,
        "crown": SVG_CROWN,
        "family": SVG_FAMILY,
    }
    return mapping.get(key, SVG_CAKE)(size)

def get_event_icon(text, size=12):
    """Return a crisp SVG icon matching a Tamil festival, holiday, or viratham name."""
    t = text or ""
    if "குடியரசு" in t or "சுதந்திர" in t or "காந்தி" in t:
        return SVG_FLAG(size)
    if "பொங்கல்" in t or "உழவர்" in t or "திருவள்ளுவர்" in t:
        return SVG_PONGAL(size) if "மாட்டு" not in t else SVG_COW(size)
    if "போகி" in t:
        return SVG_BONFIRE(size)
    if "தைப்பூசம்" in t or "பங்குனி உத்திரம்" in t or "வைகாசி விசாகம்" in t or "சஷ்டி" in t or "சூரசம்ஹாரம்" in t or "திருக்கல்யாணம்" in t or "ஆடி கிருத்திகை" in t:
        return SVG_VEL(size)
    if "சிவராத்திரி" in t or "பிரதோஷம்" in t or "ஆனி திருமஞ்சனம்" in t:
        return SVG_TRISHUL(size)
    if "புத்தாண்டு" in t and "ஆங்கில" not in t:
        return SVG_KALASH(size)
    if "ஆங்கில" in t or "யுகாதி" in t:
        return SVG_STAR(size)
    if "தீபாவளி" in t or "கார்த்திகை தீபம்" in t or "கார்த்திகை" in t:
        return SVG_LAMP(size)
    if "விநாயகர்" in t or "ச.சதுர்த்தி" in t or "சதுர்த்தி" in t:
        return SVG_GANESHA(size)
    if "கிருஷ்ண" in t or "கோகுலாஷ்டமி" in t:
        return SVG_FLUTE(size)
    if "ராம நவமி" in t or "விஜயதசமி" in t:
        return SVG_BOW(size)
    if "ஆயுத பூஜை" in t or "சரஸ்வதி" in t:
        return SVG_BOOKS(size)
    if "ஏகாதசி" in t or "புரட்டாசி" in t or "அனுமத்" in t:
        return SVG_NAMAM(size)
    if "வரலட்சுமி" in t or "ஆடிப் பூரம்" in t or "காரடையான்" in t or "நவராத்திரி" in t or "ஆவணி அவிட்டம்" in t or "காயத்ரி" in t or "மகாவீர்" in t:
        return SVG_LOTUS(size)
    if "அட்சய" in t:
        return SVG_COIN(size)
    if "ஆடிப் பெருக்கு" in t:
        return SVG_RIVER(size)
    if "ரம்ஜான்" in t or "பக்ரீத்" in t or "மொஹரம்" in t or "மிலாது" in t:
        return SVG_ISLAM(size)
    if "புனித வெள்ளி" in t or "ஈஸ்டர்" in t:
        return SVG_CROSS(size)
    if "கிறிஸ்துமஸ்" in t:
        return SVG_XMAS(size)
    if "மே தினம்" in t:
        return SVG_GEAR(size)
    if "வங்கி" in t:
        return SVG_BANK(size)
    if "அக்னி" in t or "ரத சப்தமி" in t or "ஆடிப் பிறப்பு" in t:
        return SVG_SUN(size)
    if "அமாவாசை" in t:
        return SVG_AMAVASAI(size)
    if "பௌர்ணமி" in t:
        return SVG_POURNAMI(size)
    if "வாஸ்து" in t:
        return SVG_VAASTU(size)
    if "கரிநாள்" in t:
        return SVG_KARI(size)
    return SVG_STAR(size)


def get_cell_artworks(rec):
    """Return a list of matching deity/festival/muhurtham HTML icons (supports multiple icons per day cell)."""
    fest = (rec.get("festival") or {}).get("ta", "")
    hol = (rec.get("holiday") or {}).get("ta", "")
    virs = " ".join(rec.get("virathams", []))
    combined = f"{fest} {hol} {virs}".strip()
    muh = rec.get("muhurtham") or ""

    seen = set()
    icons = []

    def add_icon(key, markup):
        if markup and key not in seen:
            seen.add(key)
            icons.append(markup)

    def img_tag(key, alt=""):
        src = ART_DATA.get(key, "")
        if not src:
            return ""
        return f'<img class="cell-art-img" src="{src}" alt="{alt}">'

    if "ஆங்கிலப் புத்தாண்டு" in combined:
        add_icon("hny", SVG_HNY_2027())
    if "குடியரசு" in combined or "சுதந்திர" in combined or "காந்தி" in combined:
        add_icon("flag", SVG_FLAG(24))
    if "ரம்ஜான்" in combined or "பக்ரீத்" in combined or "மொஹரம்" in combined or "மிலாது" in combined:
        add_icon("islam", SVG_ISLAM(22))
    if "கிறிஸ்துமஸ்" in combined:
        add_icon("xmas", SVG_XMAS(24))
    if "புனித வெள்ளி" in combined or "ஈஸ்டர்" in combined:
        add_icon("cross", SVG_CROSS(22))
    if "மாட்டுப் பொங்கல்" in combined:
        add_icon("cow", SVG_COW(24))
    if "பொங்கல்" in combined or "உழவர்" in combined:
        add_icon("pongal", img_tag("pongal", "Pongal"))
    if "போகி" in combined:
        add_icon("bonfire", SVG_BONFIRE(22))
    if "கிருஷ்ண" in combined or "கோகுலாஷ்டமி" in combined:
        add_icon("krishna", img_tag("krishna", "Krishna"))
    if "தீபாவளி" in combined or "கார்த்திகை" in combined:
        add_icon("lamp", img_tag("lamp", "Deepam"))
    if "தமிழ்ப் புத்தாண்டு" in combined or "யுகாதி" in combined:
        add_icon("kalash", SVG_KALASH(24))
    if "விநாயகர்" in combined or "சதுர்த்தி" in combined:
        add_icon("ganesha", img_tag("ganesha", "Ganesha"))
    if ("தைப்பூசம்" in combined or "பங்குனி உத்திரம்" in combined or "வைகாசி விசாகம்" in combined
            or "சூரசம்ஹாரம்" in combined or "சஷ்டி" in combined or "ஆடி கிருத்திகை" in combined
            or "திருக்கல்யாணம்" in combined):
        add_icon("murugan", img_tag("murugan", "Murugan"))
    if ("வரலட்சுமி" in combined or "ஆயுத பூஜை" in combined or "நவராத்திரி" in combined
            or "ஆடிப் பூரம்" in combined or "விஜயதசமி" in combined or "அட்சய" in combined or "காரடையான்" in combined):
        add_icon("lakshmi", img_tag("lakshmi", "Lakshmi"))
    if "சிவராத்திரி" in combined or "ஆனி திருமஞ்சனம்" in combined:
        add_icon("shiva", img_tag("shiva", "Shiva"))
    if "பிரதோஷம்" in combined:
        add_icon("nandi", img_tag("nandi", "Nandi"))
    if ("ஏகாதசி" in combined or "புரட்டாசி" in combined or "அனுமத்" in combined
            or "ராம நவமி" in combined or "ஆவணி அவிட்டம்" in combined or "திருவோணம்" in rec.get("nak_ta", "")):
        add_icon("perumal", img_tag("perumal", "Perumal"))
    if "ஆடிப் பெருக்கு" in combined:
        add_icon("river", SVG_RIVER(22))
    if "அக்னி" in combined or "ரத சப்தமி" in combined or "ஆடிப் பிறப்பு" in combined:
        add_icon("sun", SVG_SUN(22))
    if "மே தினம்" in combined:
        add_icon("gear", SVG_GEAR(20))
    if not icons and "வங்கி" in combined:
        add_icon("bank", SVG_BANK(20))

    # Chandra Darisanam crescent icon
    if "சந்திர தரிசனம்" in combined:
        add_icon("chandra", SVG_CHANDRA_DARISANAM(22).replace('class="ev-svg"', 'class="cell-art-svg"'))

    # Actual Subha Muhurtham day: include Mangalsutra / Thirumangalyam icon
    if muh == "V":
        add_icon("mangalsutra", SVG_MANGALSUTRA_VALAR(21).replace('class="ev-svg"', 'class="cell-art-svg"'))
    elif muh == "T":
        add_icon("mangalsutra", SVG_MANGALSUTRA_THEI(21).replace('class="ev-svg"', 'class="cell-art-svg"'))

    return icons


def get_cell_artwork(rec):
    """Return combined cell artwork HTML string (multiple icons supported)."""
    return "".join(get_cell_artworks(rec))
