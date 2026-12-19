import streamlit as st
import re
import json
from datetime import datetime

st.set_page_config(
    page_title="NETRA AI",
    page_icon="🛡️",
    layout="wide"
)

st.markdown("""
<style>
.stApp { background-color: #08111f; color: white; }
h1, h2, h3 { color: #38bdf8; }
</style>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

def analyse_message(messages, order_matches=False):
    conversation = " ".join(
        item["message"].lower() for item in messages
    )
    score = 0
    evidence = []
    critical = False

    rules = [
        (r"\b(otp|one time password)\b", 30, "OTP mentioned"),
        (r"\b(password|pin|cvv)\b", 35, "Sensitive credentials mentioned"),
        (r"\b(pay now|make payment|pay immediately)\b", 25, "Urgent payment request"),
        (r"\b(urgent|immediately|within 5 minutes|act now)\b", 15, "Urgency or time pressure"),
        (r"\b(keep this secret|do not tell anyone|don't tell anyone)\b", 25, "Secrecy requested"),
        (r"\b(remote access|install anydesk|screen sharing)\b", 35, "Remote access request"),
        (r"https?://|www\.", 15, "Link included in conversation"),
        (r"\b(block your account|account suspended|parcel cancelled)\b", 15, "Threat of service interruption"),
    ]

    for pattern, points, reason in rules:
        if re.search(pattern, conversation):
            score += points
            evidence.append(reason)

    credential_request = (
        r"\b(share|send|tell|provide|enter)\b.{0,30}\b(otp|password|pin|cvv)\b"
    )
    if re.search(credential_request, conversation):
        critical = True
        evidence.append("Request for sensitive credentials")

    if order_matches and not critical:
        score = max(0, score - 15)
        evidence.append("Known order context provided")

    score = min(score, 100)

    if critical or score >= 60:
        level = "HIGH"
        advice = "Do not share sensitive credentials or make payments. Verify independently through an official channel."
    elif score >= 30:
        level = "MEDIUM"
        advice = "Pause and independently verify the request before taking action."
    else:
        level = "LOW"
        advice = "No strong warning indicators were detected. Continue with normal caution."

    if not evidence:
        evidence.append("No listed warning indicators detected")

    return {
        "risk_score": score,
        "risk_level": level,
        "evidence": evidence,
        "advice": advice,
        "critical": critical,
    }

st.title("🛡️ NETRA AI")
st.subheader("नेत्र — Intelligent Digital Protection")
st.write("See the deception. Protect the trust.")
st.caption("TECHNEX'26 | Agentic Arena | Defensive simulation prototype")
st.divider()

st.header("Adaptive Conversation Monitor")
st.write("Add fictional messages one at a time. NETRA assesses the conversation as evidence changes.")

contact = st.text_input("Fictional contact name", placeholder="Example: Delivery Support")
order_matches = st.checkbox("Initial order details match a known order")
message = st.text_area("Enter the next conversation message", placeholder="Type a fictional message...")

col1, col2 = st.columns(2)
with col1:
    add_message = st.button("➕ Add Message", type="primary", use_container_width=True)
with col2:
    reset = st.button("🔄 New Conversation", use_container_width=True)

if reset:
    st.session_state.messages = []
    st.rerun()

if add_message:
    if not message.strip():
        st.warning("Please enter a message first.")
    else:
        st.session_state.messages.append({
            "contact": contact.strip() or "Unknown Contact",
            "message": message.strip(),
            "time": datetime.now().strftime("%H:%M:%S"),
        })
        st.rerun()

st.divider()
st.subheader("Conversation History")

if st.session_state.messages:
    for index, item in enumerate(st.session_state.messages, start=1):
        st.markdown(f"**Message {index} — {item['contact']} ({item['time']})**")
        st.info(item["message"])

    result = analyse_message(st.session_state.messages, order_matches)

    st.divider()
    st.subheader("Live Risk Assessment")
    c1, c2, c3 = st.columns(3)
    c1.metric("Messages", len(st.session_state.messages))
    c2.metric("Risk Score", f"{result['risk_score']}/100")
    c3.metric("Risk Level", result["risk_level"])

    if result["risk_level"] == "HIGH":
        st.error("HIGH RISK — Strong warning signs detected")
    elif result["risk_level"] == "MEDIUM":
        st.warning("MEDIUM RISK — Verification recommended")
    else:
        st.success("LOW RISK — No strong warning signs detected")

    st.subheader("Evidence Ledger")
    for item in result["evidence"]:
        st.write("• " + item)

    st.subheader("NETRA Recommendation")
    st.info(result["advice"])

    report = {
        "project": "NETRA AI",
        "generated_at": datetime.now().isoformat(),
        "conversation": st.session_state.messages,
        "analysis": result,
        "notice": "Prototype assessment based on transparent rules; not a calibrated probability or guarantee."
    }
    st.download_button(
        "⬇️ Download Incident Report",
        data=json.dumps(report, indent=2),
        file_name="NETRA_incident_report.json",
        mime="application/json"
    )
else:
    st.info("No messages yet. Add a fictional message to begin.")

st.divider()
st.caption("NETRA AI | Prototype for simulated conversations only")
