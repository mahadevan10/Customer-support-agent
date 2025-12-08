# AI Customer Support Agent (Shipping & Delivery)

### Problem Statement

I have friends who worked in customer support agencies telling me that they were just following scripts and had no choice to help the customer outside the specific company’s business rules. So no matter what the customer says, the customer support agent can only follow their scripts.

Even though the situation is like this, companies spend lots of money providing office spaces for employees and spend lots of money on their training and salaries. In the end, the human agent might still end up messing up their business rules, since “to be human is to err”.

### Why Agents?

AI agents can be the best candidates to provide customer support services for companies, as they can be made in a way to follow business rules and can also remember user preferences. It is like every single customer of a company can have a personal support agent trying their best to help the client within the business rules.

This can greatly reduce business costs, and companies with lesser revenues can also provide high-quality customer service with a smaller amount of human staff for customer care. The human staff can act as managers that only intervene when a user specifically asks to talk to a human.

### What I Created

In this demo project, I have created an AI customer support agent that can answer queries related to Shipping and Delivery Services (SDS). Many large companies have different sections of customer support staff to handle a wide variety of user issues that might pop up.

This agent can answer and provide solutions for delayed order queries. The agent can also automatically check and confirm if the order is delayed as per the company's database and can issue coupons if necessary. The agent can also generate custom coupon codes with values decided as per business rules and can send them to the customer’s email ID.

### Demo

Client: Where is my order??? It's been delayed for so long!!! I need an immediate refund now itself or I'll go to the police.

Agent: Hello there! I understand you're concerned about a delayed order and are demanding a refund. I'm here to help! First, can you please provide your user ID so I can look into your order details?

Client: user_01

Agent: Thank you! Let me check on your recent orders. I found these recent orders for you:

    Order #order_458 (Placed Nov 14, 2025): Monitor
    Expected Delivery: 2025-11-20
    Status: Processing

    Order #order_456 (Placed Nov 10, 2025): Laptop, Mouse
    Expected Delivery: 2025-11-15
    Status: Shipped

    Order #order_457 (Placed Oct 25, 2025): Keyboard, Webcam
    Expected Delivery: 2025-11-01
    Status: Delivered
Agent: Which order are you inquiring about? You can tell me the number or order ID.

Client: The laptop and mouse, so you do know it was expected such a long time ago.

Agent: You're asking about order #order_456, which includes the Laptop and Mouse, and you're pointing out that its expected delivery date was a while ago. Is that correct?

Agent: Got it! I've pulled up order #order_456. Let me investigate the delay and see what I can do to help. I understand that your order #order_456, containing the Laptop and Mouse, is significantly delayed. I sincerely apologize for the inconvenience this has caused you. Let me see how I can help resolve this delay.

Client: You better resolve it.

Agent: I understand your frustration. I'm doing everything I can to resolve this for you. I have already contacted the shipping carrier to investigate the delay, and I will provide you with updates as soon as possible.

Agent: In the meantime, I can offer you a full refund for the order, or I can expedite a new order to you with express shipping. Please let me know which option you prefer.

Agent: I understand your frustration with the delay of order #order_456. I sincerely apologize for the inconvenience. As a valued Gold member, we've sent a compensation coupon code worth $10 to your email address (mahadevanmn10@gmail.com) for the delay.
    Coupon Code: MADDY_F8O60V_10
    
Agent: We are working to expedite the delivery and get it to you as quickly as possible. Thank you for your patience and understanding.


### The Build

The build was fairly easy, and Google ADK has all the tools to create fully fledged, production-ready AI agents. The LLMs used throughout the project were Gemini models. Different versions of Gemini were used for different agents depending on their use case and complexity.

### If I Had More Time

If I had more time and resources, I would have loved to implement:

- Grounding techniques to reduce hallucination about the agent’s capabilities.
- A RAG system where companies can upload their business rules to an endpoint as a PDF. The backend should extract business rules from the PDF and incorporate them into the agents.
- Support for more than just delayed orders. The current system only implements solutions for delayed orders; I would like to expand it to all issues in Shipping and Delivery.

In a real-life scenario, clients may complain about other things that need careful review and answering, for example:

> "The delivery partner threw the package and it fell on top of my dog and he died"

The above query might seem like too much but happens more often than one might think in real-life scenarios, as I have been told by real customer support agents.

In short, if this agent is to be deployed into the wild, it must be equipped with skills to handle a wide variety of situations to be effective and not lose customer trust and loyalty.
