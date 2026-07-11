import streamlit as st
import json

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Provider Search Assistant",
    page_icon="🏥"
)

st.title("🏥 Provider Search & Claims Recommendation Assistant")

# -----------------------------
# Load Provider Database
# -----------------------------
with open("backend/provider_data.json", "r") as f:
    providers = json.load(f)

# -----------------------------
# Login Section
# -----------------------------
role = st.radio(
    "Select User Type",
    ["User", "Admin"]
)

admin_logged_in = False

if role == "Admin":

    password = st.text_input(
        "Enter Admin Password",
        type="password"
    )

    if password == "admin_usr$123":
        admin_logged_in = True
        st.success("Admin Login Successful")
    else:
        st.warning("Enter valid Admin Password")

# -----------------------------
# Provider Search Section
# -----------------------------
st.header("Provider Search")

provider_name = st.text_input(
    "Enter Provider Name"
)

if st.button("Search Provider"):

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

            # Recommendation Logic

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

# -----------------------------
# Admin Section
# -----------------------------
if admin_logged_in:

    st.header("Admin Provider Maintenance")

    provider_id = st.text_input(
        "Provider ID"
    )

    first_name = st.text_input(
        "First Name"
    )

    last_name = st.text_input(
        "Last Name"
    )

    if st.button("Add Provider"):

        st.success(
            f"Provider {first_name} {last_name} would be added to database."
        )

        st.info(
            "Database Save functionality will be implemented next."
        )