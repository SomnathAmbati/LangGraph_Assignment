python -m Project2.app


Should NOT use Tavily
--What is Python?
--Explain recursion.
--Who created Java?
--2 + 2

Should use Tavily
Latest AI news
Who won FIFA World Cup this year?
Current Bitcoin price
Today's weather in Banglore
What is current date?


## Graph

                    START
                       │
                       ▼
               ┌────────────┐
               │  Chatbot   │
               └────────────┘
                  │      │
        No Tool   │      │ Tool Call
                  ▼      ▼
                END   ┌──────────┐
                      │ ToolNode │
                      └──────────┘
                           │
                           ▼
                      ┌────────────┐
                      │  Chatbot   │
                      └────────────┘
                           │
                           ▼
                          END