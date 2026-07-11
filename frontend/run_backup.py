import streamlit as st
import json

st.set_page_config(
    page_title="Provider Search Assistant",
    page_icon="🏥"
)

st.title("🏥 Provider Search & Claims Recommendation Assistant")

with open("backend/provider_data.json", "r") as f:
    providers = json.load(f)

provider_name = st.text_input(
    "Enter Provider Name"
)

if st.button("Search"):

    found = False

    for provider in providers:

        full_name = (
            provider["first_name"] +
            " " +
            provider["last_name"]
        )

        if provider_name.lower() == full_name.lower():

            found = True

            st.success("Provider Found")

            st.write(
                f"Provider ID: {provider['provider_id']}"
            )

            st.write(
                f"Provider Type: {provider['provider_type']}"
            )

            st.write(
                f"Network Type: {provider['network_type']}"
            )

            st.write(
                f"ZIP Code: {provider['zip_code']}"
            )

            st.write(
                f"Status: {provider['status']}"
            )

            st.write(
                f"Allowed Amount: ${provider['allowed_amount']}"
            )

            if (
                provider["network_type"] == "NON-PAR"
                and provider["status"] == "Active"
            ):

                st.info(
                    "Recommended Action: Use NON-PAR Pricing Guidance"
                )

            elif provider["status"] == "Inactive":

                st.warning(
                    "Recommended Action: Hold Claim"
                )

            else:

                st.success(
                    "Recommended Action: Proceed with Standard Processing"
                )

            break

    if not found:

        st.error("Provider Not Found")