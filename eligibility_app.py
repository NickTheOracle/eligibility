import streamlit as st

st.title("Citizenship/Immigration Path Screener (CRBA vs N-600 vs I-130)")

st.write("Answer to determine whether the child appears to fit CRBA, N-600, or I-130.")

# --- Core facts ---
born_abroad = st.radio("Was the child born outside the United States?", ["Yes", "No"])

if born_abroad == "No":
    st.info("Child born in the U.S. is a U.S. citizen by birth (14th Amendment). This tool focuses on children born abroad.")
else:
    under_18 = st.radio("Is the child under 18 now?", ["Yes", "No"])
    child_location = st.radio("Where does the child live now?", ["Inside the U.S.", "Outside the U.S."])

    # Parent at time of birth
    parent_citizen_at_birth = st.radio(
        "Was at least one parent a U.S. citizen at the time of the child's birth?",
        ["Yes", "No"]
    )
    parent_residency = st.radio(
        "Did that U.S. citizen parent satisfy the required U.S. physical presence/residence **before** the birth?",
        ["Yes", "No", "Not sure"]
    )

    # If the parent naturalized after birth (derivation path)
    parent_naturalized_after_birth = st.radio(
        "Did a parent become a U.S. citizen **after** the child's birth?",
        ["Yes", "No"]
    )

    # Derivation prerequisites (INA §320)
    is_LPR = st.radio("If the child is in the U.S., does the child have lawful permanent resident (green card) status?", ["Yes", "No", "N/A (outside U.S.)"])
    living_with_citizen_parent = st.radio("If in the U.S., is the child in the legal and physical custody of the U.S. citizen parent?", ["Yes", "No", "N/A (outside U.S.)"])

st.markdown("---")

if st.button("Determine Path"):
    # Defaults
    result = None
    notes = []

    if born_abroad == "No":
        result = "Outside scope (U.S.-born → citizen at birth)."
    else:
        # A) Citizenship at birth (CRBA / N-600 as proof)
        if parent_citizen_at_birth == "Yes" and parent_residency == "Yes":
            if child_location == "Outside the U.S." and under_18 == "Yes":
                result = "CRBA"
                notes.append("Child appears to have acquired citizenship at birth. Apply for CRBA + U.S. passport at post.")
            elif child_location == "Inside the U.S.":
                result = "N-600"
                notes.append("Child appears to have acquired citizenship at birth. File N-600 for proof while in the U.S.")
            else:
                result = "N-600"
                notes.append("If inside the U.S., file N-600 for proof. If outside and over 18, apply for a U.S. passport at post with evidence of transmission.")
        # B) Derivation after birth (INA §320 → N-600) – requires LPR + under 18 + living with citizen parent in U.S.
        elif parent_naturalized_after_birth == "Yes":
            if (child_location == "Inside the U.S."
                and under_18 == "Yes"
                and is_LPR == "Yes"
                and living_with_citizen_parent == "Yes"):
                result = "N-600"
                notes.append("Child likely derived citizenship under INA §320. File N-600.")
            else:
                result = "I-130"
                notes.append("Child did not yet meet §320 conditions. File I-130 so the child can immigrate; after entering as LPR and residing with the citizen parent while under 18, N-600 may follow.")
        # C) No citizen parent at birth and no later naturalization path → I-130
        else:
            result = "I-130"
            if parent_residency == "Not sure":
                notes.append("If the citizen parent actually met the pre-birth presence requirement, switch to CRBA/N-600. Otherwise proceed with I-130.")
            else:
                notes.append("No citizenship at birth and no derivation shown. File I-130 for immigration first.")

    # --- Output ---
    if result == "CRBA":
        st.success("Result: CRBA (Consular Report of Birth Abroad).")
    elif result == "N-600":
        st.success("Result: N-600 (Certificate of Citizenship).")
    elif result == "I-130":
        st.warning("Result: I-130 (immigrant petition) is the correct path at this stage.")
    else:
        st.info(result)

    if notes:
        st.write("Notes:")
        for n in notes:
            st.write(f"- {n}")

    st.caption("This screener provides an initial routing only. Final eligibility depends on statute in effect at the child’s birth, legitimation rules, and documentary proof of the U.S. citizen parent’s physical presence.")
