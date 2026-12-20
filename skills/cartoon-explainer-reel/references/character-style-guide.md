# 2D Cel-Shaded Indian Vector Cartoon — Character & Environment Guide

## Style Name
**2D Cel-Shaded Indian Vector Cartoon** (*Thick-Outline Cel-Shaded Mascot / Flat-Vector Comic Bust*)

## Core Vector & Ink Rules
- **Canvas ViewBox for Characters:**
  - Shopkeeper (`svgShopkeeper(expression, bizId)`): `width="362" height="410" viewBox="0 0 362 410"`
  - Presenter (`svgPresenter(pose, bizId)`): `width="390" height="410" viewBox="0 0 390 410"`
  - Customer (`svgCustomer(expression, bizId)`): `width="356" height="410" viewBox="0 0 356 410"`
- **Outline:** `#1C1410`, `stroke-width="5"` to `"6"`, `stroke-linecap="round"`, `stroke-linejoin="round"`.
- **2-Tone Cel Shading:**
  - Skin tones: `#B5775B` / `#A5694F` / `#965B42` with cel-shadow crescent on neck, right cheek/jaw (`M220 62 C250 86 ...`), and right ear (`#8A523B` / `#7A442E`).
  - Shirt cel-shadow: darker shade path on right shoulder (`M225 266 ...`).

## Required Shopkeeper Expressions (`expression`)
1. `"worried"`: Angled raised brows, white sclera eyes (`ellipse rx="13" ry="14"`), wavy mouth, two hands gripping lower counter edge (`y=346`).
2. `"relaxed"`: Cheerful arched brows, wide white toothy smile (`M154 190 Q181 222 208 190 Z`), resting hands.
3. `"thinking"`: Eyes looking up-left (`cx="141" cy="131"`), raised outer brow, hand raised resting on chin (`M132 232 ...`).

## Required Presenter Poses (`pose`) & Customer Expressions (`expression`)
- **Presenter (`svgPresenter`):** Round dark-rimmed glasses, bright blue shirt (`#2E86DE`). Poses: `"holdingQR"` (holding white `Scan करो` QR card tinted with `t.primary`) and `"waving"` (raised waving hand + `#FFD23F` motion arcs).
- **Customer (`svgCustomer`):** `"entering"` (neutral/curious mouth + optional prop like red biker helmet) and `"happy"` (big smile + dark-bezel smartphone showing green checkmark `#3B9A6E`).

## Per-Business Character & Shop Interior Matrix (Reference: Notifier)

| `bizId` | Palette (`primary` / `highlight`) | Shopkeeper Persona & Anatomy | Customer Persona | Shop Interior (`svgShopBackground`) & Counter |
| :--- | :--- | :--- | :--- | :--- |
| `tailor` | Royal Plum `#9D174D` / `#F9A8D4` | **Master Tailor (Male)**: neat dark parted hair, clean-shaven, plum shirt, yellow measuring tape around neck | Female shopper: shoulder-length hair, bindi, teal kurti | Pastel rose wall (`#FDF2F8`), fabric rolls shelf, dressmaker mannequin, wooden counter (`#D98245`) |
| `car_wash` | Ocean Blue `#0369A1` / `#7DD3FC` | **Wash Bay Specialist**: broad face, goatee, blue baseball cap, cyan waterproof apron + water drop | Car owner: dark sunglasses, mustard polo | Glossy blue tiled bay (`#E0F2FE`), soapy blue car + foam bubbles, ocean-blue counter (`#0284C7`) |
| `laundry` | Deep Teal `#0F766E` / `#5EEAD4` | **Senior Dry Clean Owner**: oval face, round glasses, silver-streaked hair & mustache, golden hanger pin | Office customer: emerald shirt + red tie | Mint studio (`#ECFEFF`), overhead garment rail with pressed clothes, teal counter (`#0F766E`) |
| `garage` | Burnt Orange `#C2410C` / `#FDBA74` | **Master Mechanic**: square jaw (`rx="54"`), clean-shaven, red headband, pocket silver wrench | Biker customer: charcoal jacket + red helmet | Industrial brick bay (`#EFECE6`), yellow/black hazard stripe, tool pegboard + oil can + spare tire, steel counter (`#475569`) |
| `repair` | Electric Violet `#6D28D9` / `#C4B5FD` | **Tech Repair Engineer**: slim face (`rx="82"`), spiky hair, rectangular glasses, forehead loupe, screwdriver | Young tech user: sky tee + purple headphones | Violet circuit-line lab (`#F3EFFE`), LED-lit glass phone display cabinet, dark-violet desk (`#312E81`) |

## Customizing for a New Domain
When adapting this skill to a new vertical (e.g., Restaurants, Clinics, Coaching Centers, Salons):
1. Keep the exact 3 character roles (`Shopkeeper/Owner`, `Presenter`, `Customer`) and 3 expressions/poses.
2. Swap `styleMap` entries in `svgShopkeeper`, `shirtMap` entries in `svgCustomer`, and `wallBgMap` / `counterMap` / `leftPropSvg` branches in `svgShopBackground` so every business type gets its own recognizable face, wardrobe prop, room props, and counter material.
