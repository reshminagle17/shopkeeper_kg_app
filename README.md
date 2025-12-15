## Shopkeeper Product Substitution Assistant

### Knowledge Graph
- Nodes: Products, Categories, Brands, Attributes
- Edges:
  - Product → IS_A → Category
  - Product → HAS_ATTRIBUTE → Attribute
  - Product → HAS_BRAND → Brand
  - Category → SIMILAR_TO → Category

The Knowledge Graph is stored in a JSON file and represents explicit
relationships instead of flat lists.

---

### Reasoning Approach
- Graph-based traversal starting from the requested product
- Same-category products are preferred
- Similar-category products are considered as fallback
- Constraints applied:
  - In-stock only
  - Max price
  - Required attributes
  - Optional brand match
- Each recommendation is accompanied by rule-based explanations

No machine learning or language models are used.

---

### Rule-Based Explanations
Each suggestion is explained using explicit rules such as:
- same_category
- similar_category
- same_brand / different_brand
- all_required_tags_matched
- cheaper_option

Rules are mapped to human-readable explanations in the UI.

---

### How to Run Locally

1. Clone the repository:
```bash
git clone <your-github-repo-link>
cd shopkeeper_kg_app
