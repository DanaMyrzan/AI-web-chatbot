\# AI Governance Policy



\## 1. Purpose and Scope



The purpose of this policy is to define rules for the safe and responsible use of the AI-powered chatbot. It covers user privacy, human oversight, transparency, risk management, and audit logging.



\## 2. Data Protection



The application uses a privacy protection mechanism to detect and mask email addresses and phone numbers in user messages.



Personal information is masked before the message is sent to the AI service. Original user messages are not stored in the audit log.



\## 3. Human Oversight



Requests related to sensitive financial decisions, such as loans and credit approvals, require human review.



The application identifies these requests and assigns the status `PENDING\_REVIEW`. Such requests are not sent to the AI service automatically.



\## 4. Transparency



Users are informed when a request requires human review through a response containing the `PENDING\_REVIEW` status.



AI-generated responses are provided by an external AI service. The application does not guarantee that all AI-generated information is accurate.



\## 5. Audit Logging



The application records important events with timestamps and event types.



Examples include:

\- User requests received.

\- Personal information masking applied.

\- Human review requested.

\- AI responses generated.

\- Governance controls triggered.



The audit log does not store original user messages, API keys, or passwords.



\## 6. Incident Reporting



Any suspected privacy violation, incorrect handling of sensitive requests, or other governance issue should be reported to the project maintainer.



Reported incidents should be reviewed, documented, and investigated. Appropriate corrective actions should be taken to prevent similar incidents in the future.



\## 7. Risk Management and Limitations



The project includes a risk register that identifies potential AI-related risks and mitigation strategies.



The current privacy mechanism detects email addresses and phone numbers but does not identify every possible type of personal information.



Human review is triggered by predefined keywords. Therefore, some sensitive requests may not be detected.



The governance mechanisms should be reviewed and improved as new risks are identified.

