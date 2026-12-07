"""Build the self-contained, phone/print-friendly field capture guide."""
from pathlib import Path
import json
from html import escape

ROOT=Path(__file__).resolve().parents[1]
P=json.loads((ROOT/'project-data.json').read_text())
BY={r['id']:r for r in P['rooms']}
DATA={
 'property':'5945 Royal Crest',
 'visit':'Tuesday, December 8, 2026',
 'purpose':'Record the measurements, pictures and details we need to refine the room layouts, furniture choices and budget.',
 'priorities':[
  ['Both-floor plan and upstairs map','Ask for a dimensioned builder/as-built plan. If unavailable, sketch the upstairs route from the stairs through the open game room to each room, bathroom and closet. Label by intended use.'],
  ['Every wall, with measurements','For each room: a labeled sketch, clear length/width, ceiling height, door/window locations and dimensions. Measure recesses separately. Pair the sketch with four corner photos and head-on wall photos.'],
  ['Movie room fit','Measure the clear display wall after the gray side-door trim, the opposite sofa wall, width between them, door swings, rear snack wall and outlets. Record the actual seated viewing position.'],
  ['Three-room shades','Primary, living and dining: every fixed window AND patio-door bank, operable leaves, approximate sizes/recesses, handle clearance and any shade prewire. Photograph controls and visible wiring.'],
  ['Child storage and circulation','Elliott: usable low walls and dormer/closet/bath access. Game room: actual play area after the path from stairs to bedrooms, plus occupied LEGO chairs and open-bin space.'],
  ['Upstairs delivery route','Record front entry, room doors, stair turns/landing, railings, headroom and final room approach. Film the entire route. Dimensions of the TV carton and sectional modules matter.']
 ],
 'general':[
  ['Tools','Phone with charged battery and storage; tape measure, laser measure if available, paper or tablet for sketches, pen. Removable floor markers can help if permitted.'],
  ['Room identifiers','Begin each room video by saying its intended use. Use consistent labels on sketch and media: primary, downstairs guest, Sam office, Elliott, upstairs guest, Jessica office, movie room and open game room.'],
  ['Photos in every room','Four corner shots, then one level, head-on shot of each wall. Include floor, baseboard and ceiling junctions. Add ceiling/fixture and doorway shots. Wide shots establish layout; normal-lens shots show details with less distortion.'],
  ['Video in every room','Make one slow continuous turn, then walk around the perimeter, looking briefly up and down. Show every door open and what it connects to; show drawers/built-ins open where they affect furniture. Pause at window banks, outlets and wall returns.'],
  ['One continuous house walkthrough','Start outside the front door, cover downstairs, go upstairs through the game room, and enter each bedroom, office and movie room. Narrate connections. A separate patio-to-pool loop helps locate outdoor furniture and routes.'],
  ['A usable sketch','Draw the room from above. Give each wall A/B/C/D; label longer or irregular runs as additional segments. Note which wall is the window/door wall so left/right never depends on camera direction.'],
  ['Measurement method','Record inches (or feet AND inches) consistently and say whether each number is measured or approximate. Measure baseboard-to-baseboard, each uninterrupted furniture wall, and every return/recess; do not combine a dormer recess with the main room rectangle.'],
  ['Doors, windows and ceiling','Record opening width/height, distances from both nearby corners to trim, sill height, trim/recess depth, hinge side and swing. Include floor-to-ceiling, lowest slope/beam, knee-wall height and the height where a bed/desk would sit.'],
  ['Power, fixtures and finishes','Photograph each wall’s outlets/switches/data ports, ceiling fixtures/fans/vents, and close-ups of permanent flooring, wood, tile and counters. Note daylight direction/time and glare at proposed screens.'],
  ['3D capture, if already available','A phone room scan is useful alongside the sketch and tape/laser measurements. Export a dimensioned plan and the actual 3D file if the tool supports it. A scan or video alone does not resolve hidden walls or establish furniture fit.'],
  ['Keep original files','Send original-resolution photos/video, the sketches and exported notes. Announce room names or photograph a room-label sheet. Cropping/editing and messenger compression can discard useful geometry and detail.']
 ],
 'rooms':[
  dict(id='foyer',priority='Delivery + fit',checks=[
   'Measure front door clear opening, threshold and the indoor approach; show the door fully open.',
   'Measure the wall/niche under the stair, baseboard-to-stair depth and usable mirror height. Proposed bench is 55 W × 18 D × 20 H inches.',
   'Photograph entry and stair from both directions, including the turn, rail, ceiling/headroom and landing.',
   'Record every tight turn on the delivery route; a 72-inch console is a separate unselected alternate and needs its own wall.'
  ],fields=['Front door clear W × H / approach','Bench wall W × usable D / mirror space','Stair clear W / landing / lowest headroom']),
  dict(id='sam',priority='Resolve conflicting dimensions',checks=[
   'Measure the actual room length/width: MLS says 19 × 14 feet while the recovered scan says 13 × 21 ft 3 in. Neither is a verified furniture plan.',
   'Measure front/side windows, glass entry, built-in projections and the clear desk/visitor seating rectangle.',
   'Capture a head-on view of every wall and both directions along the desk axis; show outlet and data locations.',
   'Note window glare at monitor positions, ceiling fixture height, chair pull-back and clear door swing.'
  ],fields=['Clear L × W × H','Built-ins / usable desk-and-visitor zone','Power / data / glare notes']),
  dict(id='guest',priority='Resolve conflicting dimensions',checks=[
   'Measure the downstairs guest main room separately from entry/bath recesses: MLS 15 × 13 feet conflicts with scan 18 ft 1 in × 13 ft 1 in.',
   'Measure bed wall, both doorway locations, front windows and the clear dresser/chair wall.',
   'Photograph closets open and show what storage already exists; this may change the new chest recommendation.',
   'Show the gray Queen bed area, bedside outlets and bath route. The retained mattress is Queen; the frame’s external size is measured later at the current house.'
  ],fields=['Main L × W / recesses','Bed wall / door offsets','Chest wall / closet storage']),
  dict(id='living',priority='Shades + TV',checks=[
   'Measure the uninterrupted TV wall, fireplace projection, window widths/sills and the clear sofa rectangle.',
   'Record outlet/data locations and visible mounting details on the intended TV wall; ask inspector about suitable structure/backing and cable routing.',
   'Show the sightline to the pool and dining room, plus the routes around both retained sofas.',
   'Capture every fixed and operable glazed section for shades; complete the shared shade-bank instructions below.',
   'Take daylight pictures looking toward AND away from the proposed owned 80-inch TV. Note direct reflections rather than relying only on a darkened listing photo.'
  ],fields=['Clear L × W × H / TV wall span','Fireplace / glazing / sofa-route offsets','Shade bank IDs / approximate W × drop']),
  dict(id='kitchen',priority='Stool fit',checks=[
   'Measure counter height, underside height, overhang depth and usable straight stool run between supports.',
   'Measure the cooking aisle and open appliance/drawer paths for the runner.',
   'Photograph both island ends, outlets, pendants and full-height cabinetry.',
   'Ask which stools, if any, will be left. The optional replacements have 26-inch seats; count and fit depend on the measured island.'
  ],fields=['Counter / underside / overhang heights','Usable stool run / leg or support locations','Cooking aisle / runner zone']),
  dict(id='dining',priority='Shades + full extension',checks=[
   'Measure the dining rectangle, sideboard wall and the passages toward kitchen, living and patio.',
   'Check the planned table at 110-inch maximum length, with chairs occupied and pulled out. Ten chairs are budgeted; eight are pictured in normal use.',
   'Allow for the 71 W × 18 D-inch sideboard and its doors; identify where the spare chair pair could be stored.',
   'Photograph the chandelier centered in the room and record its height above the floor.',
   'Capture all fixed and patio glass for motorized shades, including the narrow end section and opening leaves.'
  ],fields=['Clear L × W / maximum table zone','Sideboard span / spare chair location','Shade bank IDs / approximate W × drop']),
  dict(id='primary',priority='Shades + retained Cal King',checks=[
   'Measure the bed wall, bedside window positions, bedside clearances, dresser wall and bath/closet/patio routes.',
   'Open the closets and photograph their storage; a new dresser may be unnecessary or need relocation.',
   'Capture every fixed window and patio-door section for motorized blackout shades. Show operating leaves, handles, recesses, top mounting space and visible prewire.',
   'Photograph opposite the bed and toward the patio, plus the chair nook and ceiling fixture; the California king and teal bench are retained.',
   'Record neighboring/yard sightlines and any obvious light gaps; final fabric, side gaps and blackout detail need shade-installer confirmation.'
  ],fields=['Clear L × W × H / bed wall','Dresser wall / closet capacity','Shade bank IDs / approximate W × drop']),
  dict(id='patio',priority='TV + dining + circulation',checks=[
   'Measure the covered clear floor area and each opening, column or step. Show covered and rain-exposed edges.',
   'Mark the retained lounge footprint and an 84 × 40¼-inch dining table with six 25-inch-wide armchairs, including occupied chair pull-outs.',
   'Keep the grill working area, patio doors and routes from house to pool visible in the sketch and video.',
   'Photograph possible TV wall(s), outlets/data, wall material and the seating sightlines. Ask inspector about existing power and mounting structure at the proposed position.',
   'Photograph the ceiling/fans/lights, grill, hood and cabinetry. Ask which fixed equipment and mounts will be left.'
  ],fields=['Clear covered L × W / columns / openings','Dining and lounge zones / circulation','TV wall / power / exposure']),
  dict(id='pool',priority='Usable lawn + shade',checks=[
   'Measure the actual chaise lawn at the far short end, pool-edge paths and all gates, rather than the narrow glass-side paver strip.',
   'Test the rectangle for two 79½ × 27½-inch chaises, side tables and a separate stable umbrella base.',
   'Measure the proposed umbrella/base location and overhead/side clearances. Canopy is about 118⅛ × 78¾ inches; the actual base footprint still needs confirmation.',
   'Photograph from all four pool corners toward the house/fences and include lawn slope, surface changes, steps and gates.',
   'Note direct sun at the visit time, wet splash paths, cushion/cover storage and where furniture could be carried in from the street.'
  ],fields=['Chaise lawn W × D / surface or slope','Pool paths / gate clear openings','Umbrella-base zone / shade observations']),
  dict(id='game',priority='Essential: open circulation',checks=[
   'Start video at the top stair and walk the open route through the game room to each bedroom/office/movie room. Show the two-step hall and every opening.',
   'Sketch the full footprint and the usable play area after those routes. Record step positions, passage widths, dormers and green-paneled wall.',
   'Measure storage wall clear runs and wall height below the retained TV. Two low TROFAST units are each 36⅝ W × 17⅜ D × 20½ H inches.',
   'Mark a roughly 51 × 35-inch outer LEGO-table footprint. Then allow for two occupied chairs AND the 26 × 20½-inch rolling bin pulled out, with Elliott using it.',
   'Check the proposed 24-inch table setup and 14-inch chair seats with Elliott if he is present; record comfort and reach, not merely the footprint.',
   'Show the retained sofa/drums zone, windows, ceiling slopes, outlets and places to display finished builds. General toys/LEGO stay here; stuffies stay in his bedroom.'
  ],fields=['Full L × W / main wall spans','Stair-to-bedroom route / steps / tightest points','LEGO + chairs + open-bin working rectangle','Storage wall spans / height below TV']),
  dict(id='elliott',priority='Essential: size + low storage',checks=[
   'Identify this as the pale window-seat bedroom with the attached tub. Measure its main rectangle separately from the dormer/window-seat recess.',
   'Record all slope/knee-wall heights, closet/bath door positions and clear access to the built-in window-seat drawers.',
   'Measure free low wall runs for two horizontal KALLAX units. Each is 57⅝ W × 15⅜ D × 30⅛ H inches; together they need 115¼ inches BEFORE gaps. They can be split between walls.',
   'Measure the retained twin-bed wall and the 36-inch study-desk zone, including chair pull-out. Show the room from the window end back toward entry.',
   'Photograph the built-in drawers OPEN and the clear wall above the proposed bed for the Avengers decal. Record potential storage anchoring surfaces for installer verification. Keep general toys out of this room.',
   'Count or photograph the largest stuffies later at the current house so we can judge bin/cubby capacity.'
  ],fields=['Main L × W / dormer W × D','Knee wall / height at bed and storage','Free low wall spans / closet-bath-drawer access']),
  dict(id='flexbed',priority='Essential: Queen under slope',checks=[
   'Identify this as the dark window-bench room with black fan and attached shower bath. Measure its main rectangle and dormer separately.',
   'We have not resolved which window-seat bedroom is the MLS 14 × 13 versus 16 × 12 feet. Record actual spans for BOTH this room and Elliott’s room.',
   'Measure the right knee wall: proposed Queen frame is 63 W × 82¾ L × 45 H inches. Frame plus two 20-inch nightstands uses 103 inches BEFORE gaps.',
   'Record ceiling height at the headboard and where a person sits up in bed; measure any required bed setback from the sloping wall.',
   'Show bed-foot clearance, closet/bath/hall door swings, bench drawers and bedside outlet locations.'
  ],fields=['Main L × W / dormer W × D','Bed wall span / knee wall and headboard headroom','Bed setback / foot route / door swings']),
  dict(id='jessica',priority='Confirm room dimensions',checks=[
   'Identify the room with the pool-facing gridded window and curved-front vanity in its connected bath. Measure the main rectangle, wall return and ceiling steps.',
   'Confirm the actual bedroom boundary; an approach/landing window seen on video must not be counted as inside the office.',
   'Measure desk/chair working depth, closed-storage wall and the lounge-chair corner; preserve the bathroom/entry approach.',
   'Photograph every wall, window/sill, outlets/data and the connected bath/closet. Capture both directions along the desk axis.',
   'Note screen glare, daylight, privacy and existing storage; these influence desk direction and how much new cabinetry we need.'
  ],fields=['Clear L × W × H / wall return','Desk zone / storage wall / doorway offsets','Outlets / data / daylight observations']),
  dict(id='bonus',priority='Essential: movie room',checks=[
   'Identify the separate room with an end window, gray side door, flat ceiling and fan. The 12 × 17-foot listing match remains provisional; measure every wall/return.',
   'Measure the display-wall span from the gray SIDE-DOOR TRIM to the window wall; show that door open. Measure the wall opposite it and the width between finished walls.',
   'Mark the selected 125-inch sectional with 64-inch chaise depth at window end; normal body depth is 46 inches. Mark the 43 × 27-inch ottoman away from the entry.',
   'For TV: panel is 85.83 W × 49.09 H inches without feet. Record clear mounting rectangle, wall structure, outlets and actual seated eye-to-screen distance from center AND end seats.',
   'For projection comparison: fixed screen outer drawing is about 105.4 W × 60 H inches; visible image 104.6 × 58.8. Cabinet is 86.61 inches wide and approximately 28.35 inches deep deployed, plus actual service clearance. Confirm bundle dimensions before purchase.',
   'Measure the rear snack-wall span. Cabinet plus fridge body is 46¾ inches wide BEFORE gaps. Cabinet is 19 inches deep; fridge reaches 31¼ inches deep with door open. Show all door and walking paths.',
   'Photograph ALL outlets and data/AV points. Two physical rear speakers and the sub need power. Ask inspector to identify existing wall structure, accessible cable routes and nearby usable outlets.',
   'Record ceiling/fan height and window/recess dimensions. Take daytime views toward both screen wall and window. Movie-room shades are not included in the three-room allowance.',
   'If practical, compare normal speech heard from adjacent bedrooms with the movie-room door open/closed, and note HVAC/fan noise. This is a listening observation, not an acoustic test.',
   'Capture a true reverse view toward the entry/snack wall. A projection soundbar position must be checked by the installer against the light beam and full cabinet movement.'
  ],fields=['Actual L × W × H / fan drop','Clear display wall after door trim / door swing','Sofa wall / occupied route / seated viewing distances','Snack wall / outlets / fridge door space']),
  dict(id='utility',priority='Use existing storage',checks=[
   'Photograph primary/guest bath storage open, useful counter space and any clear hamper or child-step-stool spot.',
   'Measure laundry spaces for hamper(s), cabinet-door access and the walking route. Record appliance arrangements without assuming replacements.',
   'Photograph mudroom built-ins open, bench/cubby sizes and the path through adjoining doors.',
   'Ask about paint, flooring/tile/wood finish identifiers and spare materials. These can help match later furniture and shade fabrics.'
  ],fields=['Bath storage / hamper and stool spots','Laundry hamper / route dimensions','Mudroom bench / cubbies / doorways'])
 ],
 'shadeGuide':[
  'Use one bank ID per glass group (for example Primary-P1, Living-L1, Dining-D1) and repeat it on sketch, photo and notes.',
  'Take one straight-on full-bank photo plus close-ups of the top mounting area/recess, jambs, handles/locks, hinges/tracks and sill/floor.',
  'Record overall bank width/drop and each section’s approximate width. Mark fixed glass, each operating leaf, swing/slide direction and handle projection. Show doors open and closed.',
  'Photograph visible shade wiring, wall plates, supplies/transformers, remotes, labels and any wiring-plan documents. Ask inspector to identify what is present and accessible; shade installer confirms compatibility.',
  'Measure available recess depth and clear mounting surface, ceiling/cornice obstructions and accessible battery-service space.',
  'Primary target: opaque blackout; living/dining: coordinated translucent privacy/glare control. Record actual sightlines and desired privacy; fabric samples and edge treatment are separate installer decisions.',
  'Only primary/living/dining are in the provisional $22,000 installed allowance. These are survey notes for quotes, not fabrication dimensions or an approved roller count.'
 ],
 'inspector':[
  'Identify existing shade prewire/control supplies in the three requested rooms and whether its route/labels can be documented. Final shade-motor compatibility is for the shade installer.',
  'Identify available power, existing data/coax/speaker/HDMI routes and visible mounting support at living-room, movie-room and outdoor-TV positions; point out where a specialist needs to investigate.',
  'Show any observed moisture, wall/floor damage, unevenness or outdoor surface/drainage issue that could change furniture placement, installation or timing. Record the inspection-report location and recommended specialist follow-up.',
  'Point out existing access panels, service clearances, vents and controls that new cabinets, sofas or storage must leave accessible.',
  'Note practical limits affecting the proposed drink fridge and AV setup: outlet position, existing circuit information where identified, cable routes and front ventilation/door opening. Appliance/AV installers confirm final requirements.'
 ],
 'documents':[
  'Dimensioned plans for BOTH floors, with room labels, doors/windows, ceiling slopes/heights and any changes from the builder drawings. An editable CAD file is useful if available.',
  'Window/door schedule or manufacturer/order labels; any previous motorized-shade bid, measurements, wiring diagrams or rough-in photos.',
  'Electrical/low-voltage plan and existing AV/network wiring map, equipment labels, remotes and relevant installation manuals.',
  'List of the fixtures, shades/controls, TV mounts, stools, patio/grill equipment and other furnishings the owners intend to leave.',
  'Paint/finish schedule, flooring/stone/tile/wood identifiers and information about spare materials.',
  'Inspection photos/report identifying any issue affecting mounting surfaces, floors, power, moisture or outdoor placement.'
 ],
 'currentHouse':[
  'Measure retained sofas, chair, coffee table, desk/task chair, patio lounge, drum setup and every bed FRAME: full outside W × D × H, not just mattress size.',
  'Confirm all retained bedroom nightstands, teal bench and other storage dimensions; photograph largest stuffies and approximate quantities.',
  'Photograph TV model labels and measure screen/panel sizes. We already plan to reuse owned TVs outside the dedicated movie-room alternative.',
  'For large pieces, photograph labels or module connections and note removable feet/arms only if confirmed. Delivery teams should verify the actual module/carton route.'
 ]
}

def h(s):return escape(str(s),quote=True)
def tasks(rows,prefix):
 out=[]
 for n,row in enumerate(rows):
  title,body=row if isinstance(row,list) else ('',row)
  label=(f'<strong>{h(title)}.</strong> ' if title else '')+h(body)
  out.append(f'<label class="task"><input type="checkbox" data-save="{prefix}-{n}"><span>{label}</span></label>')
 return ''.join(out)
def notes(key,label='Measurements, observations and media filenames'):
 return f'<label class="notes">{h(label)}<textarea rows="4" data-save="{h(key)}" placeholder="Record units and whether measured or approximate."></textarea></label>'
room_cards=[]
for r in DATA['rooms']:
 base=BY[r['id']];images=base['angles'] if r['id']=='utility' else base['angles'][:2]
 room_cards.append(f'''<details class="room" id="room-{h(r['id'])}"><summary><span>{h(base['name'])}</span><small>{h(r['priority'])}</small></summary><div class="room-body"><div class="reference">{''.join(f'<a href="assets/{h(a["sourceImage"])}" target="_blank"><img loading="lazy" src="assets/{h(a["sourceImage"])}" alt="Actual house reference for {h(base["name"])}"><span>Actual house · {h(a["title"])}</span></a>' for a in images)}</div><p class="small"><a href="./?room={h(r['id'])}">Open furnishing plan and product sizes ↗</a></p>{tasks(r['checks'],r['id'])}<div class="fields">{''.join(f'<label>{h(label)}<input type="text" data-save="{h(r["id"])}-measure-{n}" placeholder="inches, or feet + inches"></label>' for n,label in enumerate(r['fields']))}</div>{notes(r['id']+'-notes')}</div></details>''')
document='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow,noarchive"><title>Royal Crest walkthrough capture checklist</title><style>
:root{--bg:#f6f3ec;--paper:#fffefa;--ink:#292d27;--muted:#62695e;--line:#d8d8ca;--green:#385440}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}main{max-width:1000px;margin:auto;padding:28px 20px 60px}h1,h2{font-family:Georgia,serif;font-weight:400;line-height:1.2}h1{font-size:40px;margin:10px 0 16px}h2{font-size:27px;margin:26px 0 14px}p{margin:12px 0}a{color:var(--green);text-underline-offset:3px}button,select,input,textarea{font:inherit}button,a,input,summary{touch-action:manipulation}.kicker{font-size:12px;text-transform:uppercase;letter-spacing:.1em;color:var(--muted)}.small,small{font-size:13px;color:var(--muted)}.box{background:var(--paper);border:1px solid var(--line);padding:20px;border-radius:7px;margin:18px 0}.task{display:flex;align-items:flex-start;gap:12px;padding:11px 0;border-bottom:1px solid #e9e8de;break-inside:avoid}.task input{width:23px;height:23px;flex:none;margin-top:2px;accent-color:var(--green)}.task:has(input:checked) span{color:#70786b}.toolbar{display:flex;gap:9px;flex-wrap:wrap;margin:20px 0}.button,button{border:1px solid var(--line);padding:10px 14px;background:var(--paper);border-radius:5px;color:var(--green);cursor:pointer;text-decoration:none}.primary{background:var(--green);color:white}.jump{width:100%;padding:12px;background:white;border:1px solid var(--line);border-radius:5px;color:var(--ink)}.room{border:1px solid var(--line);background:var(--paper);border-radius:7px;margin:14px 0;scroll-margin-top:15px}.room>summary{padding:16px;cursor:pointer;display:flex;justify-content:space-between;gap:14px;align-items:center}.room>summary span{font-size:20px;font-weight:600}.room>summary small{background:#e7ecdf;color:var(--green);padding:4px 8px;border-radius:4px;text-align:right}.room-body{padding:0 20px 20px}.reference{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:5px 0 16px}.reference a{text-decoration:none;font-size:12px;color:var(--muted)}.reference img{width:100%;aspect-ratio:16/10;object-fit:cover;display:block;margin-bottom:5px}.fields{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:18px 0}.fields label,.notes{display:block;font-size:14px;color:var(--muted)}input[type=text],textarea{display:block;width:100%;padding:10px;background:white;color:var(--ink);border:1px solid #bfc5b6;border-radius:4px;margin-top:6px}textarea{resize:vertical}.measure-diagram{width:100%;height:auto;max-height:300px;margin:14px 0}.status{font-size:13px;color:var(--green);min-height:22px}.priority-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}.priority-grid article{padding:14px;background:#e7ecdf;border-radius:5px}.priority-grid strong{display:block;margin-bottom:6px}.priority-grid p{font-size:14px;margin:0}.notice{border-left:3px solid #8b9e7c;padding-left:13px;color:var(--muted)}.divider{border:0;border-top:1px solid var(--line);margin:30px 0}.print-value{display:none}button:focus-visible,a:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible,summary:focus-visible{outline:3px solid #a87f31;outline-offset:3px}@media(max-width:600px){main{padding:20px 15px 45px}h1{font-size:33px}.box{padding:15px}.priority-grid,.fields{grid-template-columns:1fr}.room>summary{align-items:flex-start}.room>summary span{font-size:18px}.room>summary small{max-width:145px}.room-body{padding:0 14px 16px}.reference{gap:8px}.toolbar>*{flex:1 1 45%;text-align:center}}
@media print{@page{margin:14mm}body{background:white;font-size:11px}main{padding:0;max-width:none}h1{font-size:26px}h2{font-size:21px}.toolbar,.jump-wrap,.status,.print-hide{display:none!important}.box{padding:12px}.room{break-before:auto}.room>summary{break-after:avoid;padding:10px}.reference{max-width:600px}.reference img{max-height:130px;object-fit:contain}.task{padding:6px 0}.task input{width:15px;height:15px}.fields{gap:7px}.fields label,.notes{font-size:11px}input[type=text]{padding:5px}.notes textarea{display:none}.print-value{display:block;min-height:50px;white-space:pre-wrap;border:1px solid #ccc;padding:7px;margin-top:6px}.room-body{padding:0 12px 12px}a{color:inherit}.priority-grid article{background:#eee}input[type=text]{color:black}.fields input{min-height:28px}}
</style></head><body><main><div class="kicker">5945 Royal Crest · field guide</div><h1>Your Royal Crest walkthrough.</h1><p><strong>__VISIT__</strong> · __PURPOSE__</p><div class="toolbar"><a class="button" href="./?view=rooms">Furniture project ↗</a><button id="expand">Open all rooms</button><button id="print">Print / save as PDF</button><button class="primary" id="export">Export notes & checks</button></div><p class="small">Checks and notes save on this device. Export the notes to share them; photos and video are sent separately. Visiting this page does not upload your notes.</p><p class="status" id="status" role="status"></p>
<h2>If time is tight, get these six things.</h2><div class="priority-grid">__PRIORITIES__</div>
<section class="box"><h2 style="margin-top:0">The photo, video and measurement routine</h2>__GENERAL__<p class="notice">For more reliable room visuals and any later 3D layout, the critical combination is complete wall coverage + door/window locations + a dimensioned sketch. Listing dimensions remain provisional.</p>
<svg class="measure-diagram" viewBox="0 0 850 285" role="img" aria-label="Illustrative room sketch: label wall segments, door swing, window offsets and a separate recess. This is not the Royal Crest floor plan."><rect x="0" y="0" width="850" height="285" fill="#f6f3ec"/><path d="M110 50H350V25H465V50H690V235H430M360 235H110Z" fill="white" stroke="#385440" stroke-width="4"/><path d="M360 235V165M360 165A70 70 0 0 1 430 235" fill="none" stroke="#a56c35" stroke-width="2"/><path d="M540 47H635M540 53H635" stroke="#46778a" stroke-width="3"/><g fill="#292d27" font-family="sans-serif" font-size="16"><text x="185" y="38">A · wall runs + offsets</text><text x="355" y="17">separate recess</text><text x="710" y="135">B</text><text x="210" y="264">C · door offset + swing</text><text x="82" y="140">D</text><text x="520" y="85">window W × H</text><text x="225" y="132">clear floor length × width</text><text x="225" y="159">ceiling / knee-wall heights</text><text x="165" y="199">mark outlets, vents and built-ins</text></g></svg><p class="small">Illustrative measurement key only; this drawing is not the house floor plan.</p>__GENERALNOTES__</section>
<h2>Room-by-room field notes</h2><p class="notice">Upstairs: the game room is the open landing you walk through. Elliott’s room, the upstairs guest suite and Jessica’s office are the three bedroom spaces; the separate bonus room is the movie room. We still need a measured upstairs plan and exact room sizes.</p><div class="jump-wrap"><label for="jump">Jump to a room</label><select class="jump" id="jump"><option value="">Choose room…</option>__OPTIONS__</select></div>__ROOMS__
<section class="box" id="shade-guide"><h2 style="margin-top:0">Shade-bank survey: primary, living and dining</h2>__SHADES____SHADENOTES__</section>
<section class="box" id="inspector"><h2 style="margin-top:0">Questions for the inspector that help this project</h2><p class="small">These requests supplement the home inspection. The inspector’s findings and specialist recommendations govern; shade, AV and delivery installers still verify their own work.</p>__INSPECTOR____INSPECTORNOTES__</section>
<section class="box"><h2 style="margin-top:0">Ask the agent / owner / builder for</h2>__DOCUMENTS____DOCNOTES__</section>
<section class="box"><h2 style="margin-top:0">Separate task at the current house</h2><p>These retained-piece measurements can be taken later; use the Royal Crest visit to capture the new house.</p>__CURRENT__</section><p class="notice">After the visit, send original photos/videos + labeled sketches + exported field notes + any plans or relevant inspection pages. Measurements can replace the current assumptions and let us refine the layouts, quantities and installation quotes.</p><p class="small">Prepared from the current furniture catalog and the recovered room-identity/dimension audit. No purchase selections or prices are changed by this checklist.</p></main><script>
(()=>{'use strict';const key='royal-crest-walkthrough-v1',fields=[...document.querySelectorAll('[data-save]')],status=document.getElementById('status');let saved={};try{saved=JSON.parse(localStorage.getItem(key)||'{}')}catch{}function values(){return Object.fromEntries(fields.map(el=>[el.dataset.save,el.type==='checkbox'?el.checked:el.value]));}function syncPrint(){document.querySelectorAll('.notes').forEach(label=>{let div=label.querySelector('.print-value');if(!div){div=document.createElement('div');div.className='print-value';label.append(div)}div.textContent=label.querySelector('textarea').value});}function save(){try{localStorage.setItem(key,JSON.stringify(values()));status.textContent='Saved on this device.'}catch{status.textContent='Could not save on this device. Export your notes to keep them.'}syncPrint();}fields.forEach(el=>{if(Object.hasOwn(saved,el.dataset.save)){if(el.type==='checkbox')el.checked=!!saved[el.dataset.save];else el.value=String(saved[el.dataset.save]??'')}el.addEventListener('input',save);el.addEventListener('change',save)});syncPrint();document.getElementById('jump').onchange=e=>{const el=document.getElementById('room-'+e.target.value);if(el){el.open=true;el.scrollIntoView({behavior:'smooth',block:'start'})}};document.getElementById('expand').onclick=()=>document.querySelectorAll('details.room').forEach(el=>el.open=true);let before=[];function expandPrint(){before=[...document.querySelectorAll('details.room')].map(el=>[el,el.open]);before.forEach(([el])=>el.open=true);syncPrint()}window.addEventListener('beforeprint',expandPrint);window.addEventListener('afterprint',()=>before.forEach(([el,open])=>el.open=open));document.getElementById('print').onclick=async()=>{const btn=document.getElementById('print');btn.disabled=true;await Promise.allSettled([...document.querySelectorAll('.reference img')].map(im=>{im.loading='eager';return im.decode()}));window.print();btn.disabled=false};document.getElementById('export').onclick=()=>{const data={project:'Royal Crest furniture planning',visit:'2026-12-08',fieldNotes:values(),fieldLabels:Object.fromEntries(fields.map(el=>[el.dataset.save,el.closest('label')?.textContent.trim()||el.dataset.save]))};const blob=new Blob([JSON.stringify(data,null,2)],{type:'application/json'}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download='royal-crest-walkthrough-notes.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);status.textContent='Notes exported. Send this file with the photos, videos and sketches.'};})();
</script></body></html>'''
replacements={
 '__VISIT__':h(DATA['visit']), '__PURPOSE__':h(DATA['purpose']),
 '__PRIORITIES__':''.join(f'<article><strong>{n+1}. {h(t)}</strong><p>{h(b)}</p></article>' for n,(t,b) in enumerate(DATA['priorities'])),
 '__GENERAL__':tasks(DATA['general'],'general'),'__GENERALNOTES__':notes('general-notes','Upstairs map / room labels / capture notes'),
 '__OPTIONS__':''.join(f'<option value="{h(r["id"])}">{h(BY[r["id"]]["name"])}</option>' for r in DATA['rooms']),
 '__ROOMS__':''.join(room_cards),'__SHADES__':tasks(DATA['shadeGuide'],'shade-guide'),'__SHADENOTES__':notes('shade-bank-notes','Bank IDs, dimensions, power details and photo filenames'),
 '__INSPECTOR__':tasks(DATA['inspector'],'inspector'),'__INSPECTORNOTES__':notes('inspector-notes','Inspector findings / report item numbers / recommended specialist'),
 '__DOCUMENTS__':tasks(DATA['documents'],'documents'),'__DOCNOTES__':notes('document-notes','Documents received / who can provide missing plans'),
 '__CURRENT__':tasks(DATA['currentHouse'],'current-house')
}
for a,b in replacements.items():document=document.replace(a,b)
(ROOT/'walkthrough-checklist.html').write_text(document)
(ROOT/'walkthrough-checklist-data.json').write_text(json.dumps(DATA,ensure_ascii=False,indent=2)+'\n')
print('Built walkthrough checklist:',len(DATA['rooms']),'room cards')
