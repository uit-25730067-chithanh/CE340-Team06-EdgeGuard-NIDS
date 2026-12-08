#!/usr/bin/env python3
"""Generate crisp Canva/Slidesgo-style flat editorial vector illustrations (SVG -> Retina PNG)
strictly in EdgeGuard NIDS's authentic palette (#10B981 Emerald, #065F46 Forest, #111827 Charcoal, #EF4444 Alert).
"""

from pathlib import Path
import subprocess

ASSETS_DIR = Path(__file__).resolve().parent.parent / "draft" / "edgeguard-app" / "slides" / "assets"

# Shared SVG defs for subtle flat-editorial polish (soft shadow + crisp emerald gradients)
_DEFS = """
  <defs>
    <linearGradient id="emeraldGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#34D399"/>
      <stop offset="100%" stop-color="#059669"/>
    </linearGradient>
    <linearGradient id="forestGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#065F46"/>
      <stop offset="100%" stop-color="#064E3B"/>
    </linearGradient>
    <linearGradient id="screenGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="100%" stop-color="#F3F4F6"/>
    </linearGradient>
    <linearGradient id="redGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#F87171"/>
      <stop offset="100%" stop-color="#DC2626"/>
    </linearGradient>
    <filter id="softShadow" x="-15%" y="-15%" width="130%" height="140%">
      <feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#0F172A" flood-opacity="0.10"/>
    </filter>
    <filter id="shieldGlow" x="-25%" y="-25%" width="150%" height="150%">
      <feDropShadow dx="0" dy="8" stdDeviation="16" flood-color="#10B981" flood-opacity="0.28"/>
    </filter>
  </defs>
"""


SVG_HERO_CAFE_SHIELD = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 660" width="1600" height="1320">
{_DEFS}
  <!-- Transparent background so illustration blends seamlessly over any slide canvas -->

  <!-- Organic Canva/Slidesgo soft-mint background blob -->
  <path d="M135,190 C185,78 365,44 510,92 C648,138 725,248 698,382 C672,510 545,586 385,576 C215,565 78,472 78,342 C78,274 102,235 135,190 Z" fill="#ECFDF5"/>
  <path d="M210,150 C295,95 455,105 560,178 C648,238 666,358 612,448 C556,540 408,554 282,520 C172,490 128,392 146,294 C156,236 172,175 210,150 Z" fill="#D1FAE5" opacity="0.55"/>

  <!-- Decorative subtle geometric sparkles & dots -->
  <circle cx="132" cy="148" r="8" fill="#10B981" opacity="0.28"/>
  <circle cx="672" cy="142" r="11" fill="#10B981" opacity="0.22"/>
  <circle cx="696" cy="482" r="7" fill="#065F46" opacity="0.20"/>
  <path d="M620,96 L626,110 L640,116 L626,122 L620,136 L614,122 L600,116 L614,110 Z" fill="#10B981" opacity="0.65"/>
  <path d="M118,452 L122,462 L132,466 L122,470 L118,480 L114,470 L104,466 L114,462 Z" fill="#F59E0B" opacity="0.75"/>

  <!-- Minimalist Cafe Desk Surface -->
  <rect x="86" y="484" width="628" height="18" rx="9" fill="#E5E7EB"/>
  <rect x="128" y="502" width="544" height="6" rx="3" fill="#D1D5DB" opacity="0.6"/>

  <!-- Cozy Potted Plant (right side of cafe desk) -->
  <g transform="translate(592, 368)">
    <path d="M36,74 C14,46 10,16 32,4 C48,18 48,48 40,74 Z" fill="#059669"/>
    <path d="M44,74 C44,38 58,8 82,12 C86,34 68,58 48,74 Z" fill="#10B981"/>
    <path d="M40,74 C24,56 4,46 6,28 C24,32 36,52 40,74 Z" fill="#34D399"/>
    <path d="M16,74 L68,74 L60,116 L24,116 Z" fill="#1F2937"/>
    <rect x="12" y="68" width="60" height="10" rx="5" fill="#374151"/>
  </g>

  <!-- Minimalist Coffee Mug with soft steam (left side of cafe desk) -->
  <g transform="translate(122, 392)">
    <path d="M22,22 C18,12 28,6 24,-4" fill="none" stroke="#9CA3AF" stroke-width="3.5" stroke-linecap="round"/>
    <path d="M38,20 C34,8 44,2 40,-8" fill="none" stroke="#9CA3AF" stroke-width="3.5" stroke-linecap="round"/>
    <path d="M62,48 C80,48 82,74 62,74" fill="none" stroke="#111827" stroke-width="6" stroke-linecap="round"/>
    <path d="M10,34 L64,34 L60,86 C59,90 55,92 50,92 L24,92 C19,92 15,90 14,86 Z" fill="#FFFFFF" stroke="#111827" stroke-width="4"/>
    <rect x="14" y="48" width="46" height="16" fill="#10B981" opacity="0.22"/>
    <rect x="6" y="30" width="62" height="8" rx="4" fill="#111827"/>
  </g>

  <!-- Sleek Modern Laptop (Centerpiece) -->
  <g filter="url(#softShadow)">
    <!-- Laptop Lid -->
    <rect x="218" y="218" width="356" height="236" rx="16" fill="#111827"/>
    <!-- Screen Inside -->
    <rect x="232" y="232" width="328" height="208" rx="8" fill="url(#screenGrad)"/>
    <!-- Camera dot -->
    <circle cx="396" cy="225" r="2.8" fill="#4B5563"/>

    <!-- Minimal EdgeGuard UI inside laptop screen -->
    <rect x="248" y="246" width="296" height="24" rx="6" fill="#F3F4F6"/>
    <circle cx="262" cy="258" r="4" fill="#EF4444"/>
    <circle cx="276" cy="258" r="4" fill="#F59E0B"/>
    <circle cx="290" cy="258" r="4" fill="#10B981"/>

    <!-- Concentric Radar Orb inside laptop screen (exact match to EdgeGuard app!) -->
    <circle cx="396" cy="342" r="52" fill="#10B981" opacity="0.10" stroke="#10B981" stroke-opacity="0.30" stroke-width="2"/>
    <circle cx="396" cy="342" r="34" fill="#10B981" opacity="0.18"/>
    <circle cx="396" cy="342" r="18" fill="#10B981"/>
    <!-- Minimal checkmark in orb -->
    <path d="M388,342 L394,348 L405,336" fill="none" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>

    <!-- Minimalist UI stat bars at bottom of screen -->
    <rect x="272" y="408" width="76" height="12" rx="6" fill="#D1FAE5"/>
    <rect x="358" y="408" width="76" height="12" rx="6" fill="#E5E7EB"/>
    <rect x="444" y="408" width="76" height="12" rx="6" fill="#E5E7EB"/>

    <!-- Laptop Base / Keyboard Deck -->
    <path d="M188,454 L604,454 L588,484 L204,484 Z" fill="#374151"/>
    <rect x="188" y="454" width="416" height="10" rx="4" fill="#4B5563"/>
    <rect x="356" y="454" width="80" height="5" rx="2.5" fill="#9CA3AF"/>
  </g>

  <!-- Floating Emerald Wi-Fi Signal Waves above Laptop -->
  <g transform="translate(396, 178)" fill="none" stroke-linecap="round">
    <path d="M-46,-14 A62,62 0 0,1 46,-14" stroke="#10B981" stroke-width="6" opacity="0.35"/>
    <path d="M-31,0 A42,42 0 0,1 31,0" stroke="#10B981" stroke-width="6" opacity="0.65"/>
    <path d="M-16,14 A22,22 0 0,1 16,14" stroke="#059669" stroke-width="6"/>
    <circle cx="0" cy="24" r="5" fill="#059669"/>
  </g>

  <!-- Protective Emerald Shield Badge Floating on Upper-Right -->
  <g transform="translate(516, 140)" filter="url(#shieldGlow)">
    <path d="M64,6 L118,28 L118,74 C118,112 94,140 64,154 C34,140 10,112 10,74 L10,28 Z" fill="url(#emeraldGrad)" stroke="#FFFFFF" stroke-width="6"/>
    <path d="M64,22 L104,38 L104,74 C104,104 86,126 64,138 C42,126 24,104 24,74 L24,38 Z" fill="#059669" opacity="0.35"/>
    <path d="M43,78 L58,93 L88,59" fill="none" stroke="#FFFFFF" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
  </g>

  <!-- Deflected Coral-Red PortScan Probes on Left Side (Blocked by Invisible Barrier) -->
  <g>
    <!-- Shield arc barrier on left -->
    <path d="M188,186 C158,246 158,334 188,384" fill="none" stroke="#10B981" stroke-width="5" stroke-dasharray="10 8" stroke-linecap="round"/>
    <!-- Incoming red scan pulses -->
    <line x1="78" y1="226" x2="152" y2="254" stroke="#EF4444" stroke-width="4.5" stroke-dasharray="8 7" stroke-linecap="round"/>
    <polygon points="156,256 142,244 146,260" fill="#EF4444"/>
    <line x1="66" y1="292" x2="148" y2="292" stroke="#EF4444" stroke-width="4.5" stroke-dasharray="8 7" stroke-linecap="round"/>
    <polygon points="154,292 140,284 140,300" fill="#EF4444"/>
    <line x1="86" y1="356" x2="154" y2="328" stroke="#EF4444" stroke-width="4.5" stroke-dasharray="8 7" stroke-linecap="round"/>
    <polygon points="158,326 143,324 148,339" fill="#EF4444"/>
    <!-- Small blocked X badge -->
    <circle cx="164" cy="292" r="16" fill="#FEF2F2" stroke="#EF4444" stroke-width="3"/>
    <path d="M158,286 L170,298 M170,286 L158,298" stroke="#EF4444" stroke-width="3.5" stroke-linecap="round"/>
  </g>
</svg>
"""


SVG_WIFI_THREAT = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 580" width="1600" height="1160">
{_DEFS}
  <!-- Transparent background -->

  <!-- Soft organic mint backdrop -->
  <path d="M110,150 C190,64 600,58 690,164 C758,244 740,420 648,494 C544,576 234,562 138,480 C52,406 42,224 110,150 Z" fill="#ECFDF5"/>

  <!-- Public Wi-Fi Router at Top Center -->
  <g transform="translate(324, 56)" filter="url(#softShadow)">
    <!-- Antennas -->
    <line x1="36" y1="48" x2="26" y2="6" stroke="#374151" stroke-width="7" stroke-linecap="round"/>
    <line x1="116" y1="48" x2="126" y2="6" stroke="#374151" stroke-width="7" stroke-linecap="round"/>
    <circle cx="26" cy="6" r="5" fill="#10B981"/>
    <circle cx="126" cy="6" r="5" fill="#10B981"/>
    <!-- Router body -->
    <rect x="10" y="46" width="132" height="44" rx="12" fill="#111827"/>
    <circle cx="34" cy="68" r="5" fill="#10B981"/>
    <circle cx="52" cy="68" r="5" fill="#F59E0B"/>
    <circle cx="70" cy="68" r="5" fill="#EF4444"/>
    <rect x="92" y="64" width="32" height="8" rx="4" fill="#374151"/>
  </g>

  <!-- Shared Wi-Fi Connection Arcs from Router to Both Laptops -->
  <path d="M350,152 Q245,195 206,272" fill="none" stroke="#9CA3AF" stroke-width="3.5" stroke-dasharray="7 7"/>
  <path d="M450,152 Q555,195 594,272" fill="none" stroke="#10B981" stroke-width="3.5" stroke-dasharray="7 7"/>

  <!-- LEFT: Attacker Laptop (Charcoal + Red Probe Window) -->
  <g transform="translate(68, 286)" filter="url(#softShadow)">
    <rect x="20" y="0" width="212" height="148" rx="12" fill="#1F2937"/>
    <rect x="30" y="10" width="192" height="128" rx="6" fill="#111827"/>
    <!-- Red terminal bars -->
    <circle cx="44" cy="24" r="3.5" fill="#EF4444"/>
    <circle cx="56" cy="24" r="3.5" fill="#F59E0B"/>
    <rect x="44" y="42" width="110" height="9" rx="4.5" fill="#EF4444" opacity="0.85"/>
    <rect x="44" y="60" width="146" height="8" rx="4" fill="#4B5563"/>
    <rect x="44" y="76" width="128" height="8" rx="4" fill="#EF4444" opacity="0.65"/>
    <rect x="44" y="92" width="154" height="8" rx="4" fill="#4B5563"/>
    <rect x="44" y="108" width="96" height="8" rx="4" fill="#F59E0B" opacity="0.8"/>
    <!-- Laptop base -->
    <path d="M0,148 L252,148 L238,168 L14,168 Z" fill="#374151"/>
  </g>

  <!-- Red Warning Badge above Attacker -->
  <g transform="translate(158, 226)">
    <circle cx="36" cy="30" r="24" fill="#FEF2F2" stroke="#EF4444" stroke-width="3.5"/>
    <rect x="33" y="16" width="6" height="16" rx="3" fill="#EF4444"/>
    <circle cx="36" cy="40" r="3.5" fill="#EF4444"/>
  </g>

  <!-- Multiple Red Port-Scan Probe Rays flying Left -> Right -->
  <g stroke="#EF4444" stroke-width="4" stroke-linecap="round">
    <line x1="306" y1="322" x2="438" y2="322" stroke-dasharray="9 8"/>
    <line x1="306" y1="360" x2="438" y2="360" stroke-dasharray="9 8"/>
    <line x1="306" y1="398" x2="438" y2="398" stroke-dasharray="9 8"/>
  </g>
  <polygon points="444,322 430,315 430,329" fill="#EF4444"/>
  <polygon points="444,360 430,353 430,367" fill="#EF4444"/>
  <polygon points="444,398 430,391 430,405" fill="#EF4444"/>

  <!-- VERTICAL EMERALD SHIELD BARRIER (Intercepting probes locally on-device!) -->
  <g filter="url(#shieldGlow)">
    <path d="M462,250 C446,318 446,404 462,470" fill="none" stroke="#10B981" stroke-width="8" stroke-linecap="round"/>
    <path d="M454,320 L488,334 L488,362 C488,384 474,400 454,408 C434,400 420,384 420,362 L420,334 Z" fill="url(#emeraldGrad)" stroke="#FFFFFF" stroke-width="4"/>
    <path d="M441,364 L451,374 L469,352" fill="none" stroke="#FFFFFF" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>
  </g>

  <!-- RIGHT: Protected User Laptop (Clean Silver & EdgeGuard Emerald Screen) -->
  <g transform="translate(502, 286)" filter="url(#softShadow)">
    <rect x="20" y="0" width="212" height="148" rx="12" fill="#111827"/>
    <rect x="30" y="10" width="192" height="128" rx="6" fill="#FFFFFF"/>
    <!-- EdgeGuard Radar Orb -->
    <circle cx="126" cy="70" r="34" fill="#10B981" opacity="0.14"/>
    <circle cx="126" cy="70" r="20" fill="#10B981" opacity="0.30"/>
    <circle cx="126" cy="70" r="11" fill="#10B981"/>
    <!-- Status pills -->
    <rect x="64" y="114" width="124" height="10" rx="5" fill="#D1FAE5"/>
    <!-- Base -->
    <path d="M0,148 L252,148 L238,168 L14,168 Z" fill="#D1D5DB"/>
    <rect x="0" y="148" width="252" height="6" rx="3" fill="#9CA3AF"/>
  </g>

  <!-- Subtle bottom floor line -->
  <rect x="70" y="466" width="660" height="8" rx="4" fill="#E5E7EB"/>
</svg>
"""


SVG_EDGE_AI_CHIP = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 540" width="1600" height="1080">
{_DEFS}
  <!-- Transparent background -->

  <!-- Soft mint organic shape -->
  <path d="M120,120 C220,42 570,40 676,128 C754,194 748,370 656,448 C544,540 236,522 142,442 C56,368 44,182 120,120 Z" fill="#ECFDF5"/>
  <circle cx="640" cy="116" r="14" fill="#10B981" opacity="0.22"/>
  <circle cx="144" cy="420" r="10" fill="#F59E0B" opacity="0.35"/>

  <!-- Left: Incoming Wi-Fi Packet Flow Nodes -->
  <g transform="translate(88, 178)">
    <rect x="0" y="0" width="136" height="44" rx="22" fill="#FFFFFF" stroke="#10B981" stroke-width="3"/>
    <circle cx="26" cy="22" r="8" fill="#10B981"/>
    <rect x="46" y="17" width="68" height="10" rx="5" fill="#D1FAE5"/>

    <rect x="0" y="68" width="136" height="44" rx="22" fill="#FFFFFF" stroke="#065F46" stroke-width="3"/>
    <circle cx="26" cy="90" r="8" fill="#065F46"/>
    <rect x="46" y="85" width="68" height="10" rx="5" fill="#E5E7EB"/>

    <rect x="0" y="136" width="136" height="44" rx="22" fill="#FFFFFF" stroke="#F59E0B" stroke-width="3"/>
    <circle cx="26" cy="158" r="8" fill="#F59E0B"/>
    <rect x="46" y="153" width="68" height="10" rx="5" fill="#FEF3C7"/>
  </g>

  <!-- Flow connectors Left -> Center Chip -->
  <g fill="none" stroke="#10B981" stroke-width="4" stroke-linecap="round">
    <path d="M234,200 C272,200 278,242 308,242"/>
    <path d="M234,268 L308,268"/>
    <path d="M234,336 C272,336 278,294 308,294"/>
  </g>

  <!-- Center: Compact On-Device Edge AI Chip (1D-CNN INT8 inside Laptop CPU) -->
  <g transform="translate(308, 168)" filter="url(#softShadow)">
    <!-- Chip pins -->
    <g fill="#64748B">
      <rect x="40" y="-14" width="10" height="18" rx="4"/>
      <rect x="74" y="-14" width="10" height="18" rx="4"/>
      <rect x="108" y="-14" width="10" height="18" rx="4"/>
      <rect x="142" y="-14" width="10" height="18" rx="4"/>
      <rect x="40" y="196" width="10" height="18" rx="4"/>
      <rect x="74" y="196" width="10" height="18" rx="4"/>
      <rect x="108" y="196" width="10" height="18" rx="4"/>
      <rect x="142" y="196" width="10" height="18" rx="4"/>
    </g>
    <!-- Main chip shell -->
    <rect x="0" y="0" width="192" height="200" rx="28" fill="#111827"/>
    <rect x="16" y="16" width="160" height="168" rx="18" fill="url(#forestGrad)"/>

    <!-- Minimalist Neural Network Nodes inside Chip -->
    <g stroke="#34D399" stroke-width="2.5" opacity="0.85">
      <line x1="48" y1="62" x2="96" y2="54"/>
      <line x1="48" y1="62" x2="96" y2="100"/>
      <line x1="48" y1="100" x2="96" y2="54"/>
      <line x1="48" y1="100" x2="96" y2="100"/>
      <line x1="48" y1="100" x2="96" y2="146"/>
      <line x1="48" y1="138" x2="96" y2="100"/>
      <line x1="48" y1="138" x2="96" y2="146"/>
      <line x1="96" y1="54" x2="144" y2="80"/>
      <line x1="96" y1="100" x2="144" y2="80"/>
      <line x1="96" y1="100" x2="144" y2="122"/>
      <line x1="96" y1="146" x2="144" y2="122"/>
    </g>
    <circle cx="48" cy="62" r="8" fill="#FFFFFF"/>
    <circle cx="48" cy="100" r="8" fill="#FFFFFF"/>
    <circle cx="48" cy="138" r="8" fill="#FFFFFF"/>
    <circle cx="96" cy="54" r="9" fill="#34D399"/>
    <circle cx="96" cy="100" r="9" fill="#34D399"/>
    <circle cx="96" cy="146" r="9" fill="#34D399"/>
    <circle cx="144" cy="80" r="10" fill="#10B981" stroke="#FFFFFF" stroke-width="3"/>
    <circle cx="144" cy="122" r="10" fill="#F59E0B" stroke="#FFFFFF" stroke-width="3"/>
  </g>

  <!-- Right Flow -> Instant Local Action Shield -->
  <path d="M510,268 L576,268" stroke="#10B981" stroke-width="5" stroke-linecap="round"/>
  <polygon points="586,268 570,259 570,277" fill="#10B981"/>

  <g transform="translate(592, 190)" filter="url(#shieldGlow)">
    <path d="M62,8 L116,30 L116,78 C116,116 92,144 62,158 C32,144 8,116 8,78 L8,30 Z" fill="url(#emeraldGrad)" stroke="#FFFFFF" stroke-width="5"/>
    <path d="M40,82 L56,98 L88,62" fill="none" stroke="#FFFFFF" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
</svg>
"""


SVG_CLOSING_QA = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 660" width="1600" height="1320">
{_DEFS}
  <!-- Transparent background -->

  <!-- Soft mint editorial blob -->
  <path d="M128,176 C204,64 410,48 564,108 C692,158 732,294 690,420 C648,546 476,598 312,566 C158,536 68,426 82,298 C88,242 104,212 128,176 Z" fill="#ECFDF5"/>
  <circle cx="658" cy="146" r="12" fill="#10B981" opacity="0.25"/>
  <circle cx="104" cy="242" r="10" fill="#F59E0B" opacity="0.35"/>

  <!-- Floating Minimalist Q&A Speech Bubbles -->
  <g filter="url(#softShadow)">
    <!-- Left emerald bubble -->
    <rect x="136" y="120" width="176" height="92" rx="22" fill="#10B981"/>
    <polygon points="184,210 212,210 186,238" fill="#10B981"/>
    <rect x="164" y="148" width="112" height="10" rx="5" fill="#FFFFFF" opacity="0.9"/>
    <rect x="164" y="170" width="84" height="10" rx="5" fill="#D1FAE5"/>

    <!-- Right clean white bubble -->
    <rect x="478" y="102" width="190" height="96" rx="22" fill="#FFFFFF" stroke="#D1FAE5" stroke-width="3"/>
    <polygon points="578,196 606,196 608,224" fill="#FFFFFF"/>
    <circle cx="516" cy="150" r="14" fill="#ECFDF5"/>
    <path d="M510,150 L515,155 L523,145" fill="none" stroke="#10B981" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
    <rect x="542" y="138" width="98" height="10" rx="5" fill="#111827" opacity="0.8"/>
    <rect x="542" y="158" width="76" height="10" rx="5" fill="#9CA3AF"/>
  </g>

  <!-- Central Sleek Laptop with EdgeGuard Shield -->
  <g transform="translate(216, 260)" filter="url(#softShadow)">
    <rect x="28" y="0" width="312" height="214" rx="16" fill="#111827"/>
    <rect x="42" y="14" width="284" height="186" rx="8" fill="#FFFFFF"/>
    <!-- Big Emerald Shield inside screen -->
    <g transform="translate(132, 34)">
      <path d="M52,6 L98,24 L98,64 C98,96 78,118 52,130 C26,118 6,96 6,64 L6,24 Z" fill="url(#emeraldGrad)"/>
      <path d="M34,68 L47,81 L73,51" fill="none" stroke="#FFFFFF" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/>
    </g>
    <!-- Laptop base -->
    <path d="M0,214 L368,214 L350,242 L18,242 Z" fill="#374151"/>
    <rect x="148" y="214" width="72" height="5" rx="2.5" fill="#9CA3AF"/>
  </g>

  <!-- Two Minimal Geometric Person Silhouettes (Team 6: Thanh & Cẩm) resting flush on desk -->
  <g transform="translate(110, 362)">
    <circle cx="48" cy="36" r="26" fill="#111827"/>
    <path d="M10,140 C10,94 26,74 48,74 C70,74 86,94 86,140 Z" fill="#065F46"/>
    <circle cx="48" cy="100" r="7" fill="#34D399"/>
  </g>
  <g transform="translate(596, 362)">
    <circle cx="48" cy="36" r="26" fill="#374151"/>
    <path d="M10,140 C10,94 26,74 48,74 C70,74 86,94 86,140 Z" fill="#10B981"/>
    <circle cx="48" cy="100" r="7" fill="#FFFFFF"/>
  </g>

  <!-- Ground line -->
  <rect x="82" y="502" width="636" height="10" rx="5" fill="#E5E7EB"/>
</svg>
"""


def render_all_illustrations(out_dir: Path = ASSETS_DIR) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    specs = {
        "hero": ("illus_hero_cafe_shield", SVG_HERO_CAFE_SHIELD),
        "threat": ("illus_wifi_threat", SVG_WIFI_THREAT),
        "chip": ("illus_edge_ai_chip", SVG_EDGE_AI_CHIP),
        "closing": ("illus_closing_qa", SVG_CLOSING_QA),
    }
    paths = {}
    for key, (stem, svg_code) in specs.items():
        svg_path = out_dir / f"{stem}.svg"
        png_path = out_dir / f"{stem}.png"
        svg_path.write_text(svg_code.strip() + "\n", encoding="utf-8")
        subprocess.run(
            ["rsvg-convert", "-o", str(png_path), str(svg_path)],
            check=True,
        )
        paths[key] = png_path
    return paths


if __name__ == "__main__":
    res = render_all_illustrations()
    for k, p in res.items():
        print(k, p, f"{p.stat().st_size / 1024:.1f} KB")
