# Boundary Cases Documentation

This folder contains detailed disambiguation guides for the 5 known ambiguities in the working clusters.

## The 5 Ambiguities

1. **speakers_vs_experts.md** — When someone is both a speaker and an expert
2. **venue_vs_location.md** — Building facility vs city as destination
3. **techzone_operations.md** — TechZone as managed space vs technology evaluation
4. **application_vs_products.md** — Conference app vs commercial products
5. **messaging_vs_learning.md** — Operational announcements vs educational content

## How to Use These

- **When classifying:** Check the relevant file if you encounter ambiguity
- **When building prompts:** Use decision trees to write clear instructions
- **When testing:** Use regression checklists to verify your classifier

## Quick Links

- [Speakers vs Experts](./speakers_vs_experts.md)
- [Venue vs Location](./venue_vs_location.md)
- [TechZone](./techzone_operations.md)
- [Application vs Products](./application_vs_products.md)
- [Messaging vs Learning](./messaging_vs_learning.md)

---

## Overall Ambiguity Summary

| Ambiguity | Cluster 1 | Cluster 2 | Severity | Solution |
|---|---|---|---|---|
| Speaker vs Expert | People | People | LOW | Primary evaluation context |
| Venue vs Location | Venue | Venue | LOW | Facility vs destination distinction |
| TechZone | Operations | Technology | LOW | "Who manages it?" rule |
| Application vs Products | Technology | Products | LOW | Event tool vs commercial distinction |
| Messaging vs Learning | Operations | (Parked) | LOW | Operational vs educational distinction |

