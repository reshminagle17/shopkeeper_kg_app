import streamlit as st
import json
from reasoning import find_alternatives

RULE_EXPLANATIONS = {
    "same_category": "Same category ka product hai",
    "similar_category": "Related category ka alternative hai",
    "same_brand": "Same brand ka product hai",
    "different_brand": "Different brand ka product hai",
    "cheaper_option": "Requested product se sasta hai",
    "all_required_tags_matched": "Saare required attributes match karte hain"
}


st.title("🛒 Shopkeeper Product Substitution Assistant")

with open("kg_data.json") as f:
    kg = json.load(f)

products = list(kg["products"].keys())
brands = ["amul", "nestle", "mother_dairy", "sofit"]

requested_product = st.selectbox("Select Product", products)
max_price = st.number_input("Max Price", min_value=1, value=60)
required_tags = st.multiselect("Required Tags", ["lactose_free", "veg"])
preferred_brand = st.selectbox("Preferred Brand (Optional)", [""] + brands)

if st.button("Find Alternatives"):
    req = kg["products"][requested_product]

    if req["in_stock"]:
        st.success(f"✅ {req['name']} is available at ₹{req['price']}")
    else:
        results = find_alternatives(
            requested_product,
            max_price,
            required_tags,
            preferred_brand if preferred_brand else None,
            kg
        )

        if not results:
            st.warning("❌ No suitable alternative found.")
        else:
            for r in results:
                st.subheader(r["product"])
                st.write(f"💰 Price: ₹{r['price']}")
                for rule in r["rules"]:
                    st.write(f"• {RULE_EXPLANATIONS[rule]}")

