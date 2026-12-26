\# Test Cases



| No. | Test | What I did | Expected | Result |

|-----|------|-----------|----------|--------|

| 1 | Normal question | Asked "what is an resistor" | Bot gives a short answer | Pass |

| 2 | Memory | Said "my name is hardik", then asked "so what is my name" | Bot remembers the name | Pass |

| 3 | Empty input | Pressed Enter with nothing typed | "Please type something." | Pass |

| 4 | Spaces only | Typed only spaces | "Please type something." | Pass |

| 5 | No internet | Turned WiFi off and asked a question | "Network problem..." message, no crash | Pass |

| 6 | Wrong API key | Used a fake key with the set command | "Request rejected..." message | Pass |

| 7 | Quit | Typed quit | Program ends | Pass |



Tested on 23 Dec 2026, Windows, Python 3.15.

