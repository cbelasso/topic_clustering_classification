# Boundary Case: Conference Venue vs Location (City)

**Severity:** LOW | **Frequency:** Occasional | **Rule:** Facility vs destination distinction

---

## The Ambiguity

Both topics address the physical environment. The ambiguity: "location/venue" is often used generically to mean either the building or the city.

**Question:** Is the comment about the conference *facility* or the *city as a destination*?

---

## The Rule

**Distinguish by WHAT ASPECT of the physical environment is being evaluated.**

### Decision Tree

```
Is the comment about the CONFERENCE BUILDING/FACILITY?
├─ YES (room quality, layout, accessibility, comfort, facilities)
│   └─ → CONFERENCE VENUE
│
Is the comment about the CITY/GEOGRAPHIC SETTING?
├─ YES (destination appeal, city vibe, attractions, walkability, culture)
│   └─ → LOCATION (CITY)
│
Are both mentioned equally?
└─ → Use PRIMARY EMPHASIS
    - If facility quality is main point: CONFERENCE VENUE
    - If city/destination appeal is main point: LOCATION (CITY)
```

---

## Examples

### Clear Conference Venue

| Comment | Why |
|---|---|
| "The venue was spacious and well-organized" | Facility design/layout |
| "The building had excellent Wi-Fi and comfortable seating" | Facility amenities |
| "The conference center was clean and modern" | Facility quality |
| "The venue layout made it hard to navigate between sessions" | Facility/building layout |
| "Restrooms were inadequate and the temperature was uncomfortable" | Facility comfort/conditions |

### Clear Location (City)

| Comment | Why |
|---|---|
| "The city was vibrant and full of things to do" | City/destination appeal |
| "I loved the architecture and historical feel of the location" | City character/culture |
| "The city was walkable and easy to navigate" | City walkability |
| "Great restaurants and nightlife in the area" | City attractions/amenities |
| "The location was perfect for attracting international attendees" | City as destination choice |

### Ambiguous (Both Aspects)

| Comment | Primary Emphasis | Classification |
|---|---|---|
| "The venue in Barcelona was beautiful with great architecture" | City (Barcelona known for architecture) → | **Location (City)** |
| "Beautiful building in a vibrant city" | Equal; look to second phrase (city) → | **Location (City)** |
| "The conference facility was modern and the city offered great activities" | Equal emphasis → | Score **both** (valid multi-label) |
| "Excellent venue facilities and great location for tourism" | Facility first, then location → | **Conference Venue** (primary) |

---

## Distinction Summary

| Dimension | Conference Venue | Location (City) |
|---|---|---|
| **Evaluates** | Specific building/facility | City as a destination |
| **Focus** | Infrastructure, layout, comfort, accessibility | Vibe, culture, attractions, walkability |
| **Question Being Answered** | "Is the conference building suitable?" | "Is this city a good conference destination?" |
| **Key Traits** | Room quality, cleanliness, temperature, layout, facilities | Restaurants, museums, nightlife, public transit, culture |
| **Example Praise** | "Spacious and well-designed building" | "Vibrant city with great attractions" |
| **Example Criticism** | "Poor ventilation and cramped rooms" | "Limited things to do outside conference hours" |

---

## Test Cases

### Test 1: Facility Focus
**Comment:** "The conference center had excellent meeting rooms with modern A/V equipment and comfortable seating."
- **Why:** Evaluating building facilities/quality
- **Answer:** **Conference Venue**

### Test 2: City Focus
**Comment:** "I loved exploring the city—the architecture was beautiful and there were amazing restaurants everywhere."
- **Why:** Evaluating city attractions/culture
- **Answer:** **Location (City)**

### Test 3: Combined
**Comment:** "The venue in Paris was lovely and the city was incredible to visit."
- **Why:** Both facility and city; equal emphasis
- **Answer:** **Both** (valid multi-label)

### Test 4: Facility Primary
**Comment:** "The building layout was confusing, though the surrounding city had nice cafes."
- **Why:** Primary criticism of facility; city mentioned secondary
- **Answer:** **Conference Venue**

### Test 5: City Primary
**Comment:** "While the hotel room was small, being in such a vibrant, walkable city made the overall experience wonderful."
- **Why:** Hotel complaint secondary; city appeal primary
- **Answer:** **Location (City)**

---

## Keyword Indicators

### Conference Venue
- facility, building, venue, center, space, room, layout, cleanliness, accessibility, comfortable, temperature, A/V, setup, infrastructure

### Location (City)
- city, location, destination, attractions, things to do, restaurants, culture, vibe, walkable, historic, downtown, nightlife, neighborhoods

---

## Regression Checklist

- [ ] Comments about **building quality/layout** → Conference Venue
- [ ] Comments about **city as destination** → Location (City)
- [ ] Comments about **comfort/accessibility in the facility** → Conference Venue
- [ ] Comments about **things to do/attractions** → Location (City)
- [ ] Comments mentioning both → Use primary emphasis or score both

