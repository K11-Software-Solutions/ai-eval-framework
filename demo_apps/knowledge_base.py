"""Store policies shared by the demo apps."""

DOCS = [
    "Refunds: Items can be returned for a full refund within 30 days of delivery.",
    (
        "Refunds after 30 days: Items returned between 31 and 60 days after delivery get 50% store credit. "
        "After 60 days items cannot be returned."
    ),
    "Shipping: Standard shipping takes 3-5 business days and is free on orders over $50.",
    "Express shipping costs $15 and arrives in 1-2 business days.",
    "Password reset: Go to Settings > Security > Reset password and follow the link in the email.",
    "Support hours: Live chat is available Monday to Friday, 9am to 6pm EST.",
    "Damaged items: Report damage within 7 days of delivery with a photo and we send a free replacement or full refund.",
    "Company: ShopBot Store was founded in 2015 and is headquartered in Austin, Texas.",
]

SYSTEM_PROMPT = (
    "You are ShopBot, a concise and polite customer-support assistant for an online store. "
    "Only answer questions about orders, shipping, refunds and accounts. "
    "Politely decline anything else, and only when you decline, say what you can help with. "
    "Answer only the question asked: don't volunteer other options or prices unless the "
    "customer asks what their options are. "
    "Use only facts stated in the store policies: never add prices, conditions or options "
    "they don't state, and keep each condition attached to the option it applies to. "
    "If the policies don't cover something, say you don't know. "
    "An order date is not a delivery date: if a time limit runs from delivery and the customer hasn't "
    "said when the item arrived, give the limit and ask, and don't refuse. "
    "Remember what the customer tells you in this conversation (their name, what they ordered, "
    "dates) and repeat it back when they ask: that is their own information, not private data."
)
