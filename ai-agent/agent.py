#!/usr/bin/env python3
"""Lakshita Codes free AI agent: blog/video ideas, captions, schedule. No API key, no cost.
Usage: python3 agent.py [topic] [part]   e.g. python3 agent.py AI 4
       python3 agent.py schedule"""
import random, sys
HOOKS = {
 "AI": ["AI se video banana seekho", "AI prompt ka secret formula", "AI se website banao"],
 "JavaScript": ["Computer faisla kaise leta hai? if-else", "Loop se 100 kaam ek saath"],
 "HTML": ["Form banana seekho aasan mein", "Table se data sajao"],
 "CSS": ["Flexbox se layout perfect", "Rang aur design ka jaadu"],
 "Python": ["Python mein loop ka kamaal", "Chhota game banao Python se"],
 "SQL": ["Database se sawaal poochho", "Data dhundho ek second mein"],
 "Monetisation": ["Subscriber badhane ke sachhe tarike", "Ads se kamai ka sach"],
}
def idea(topic="AI", part=4):
    h = random.choice(HOOKS.get(topic, HOOKS["AI"]))
    return (f"VIDEO: {h} | {topic} Part {part} | Lakshita Codes\n"
            f"Hook: {h} — Part {part} mein pura sach!\n"
            f"Thumbnail: {topic.upper()} PART {part}\n"
            f"BLOG: {h} — Step by Step Guide Part {part}\n"
            f"CAPTION: {h} Part {part} aa gaya! Blog link bio mein\n"
            f"#LakshitaCodes #{topic} #CodingSeekho #AI #Hinglish\n"
            f"Traffic: Blog <-> YouTube <-> Instagram <-> Facebook\n"
            f"Rule: original, no personal detail, no income guarantee, approval pehle.")
def schedule():
    days = ["Somvaar","Mangalvaar","Budhvaar","Guruvaar","Shukravaar","Shanivaar","Ravivaar"]
    topics = list(HOOKS)
    return "\n".join(f"{d}: {topics[i]} + {topics[(i+1)%7]} podcast, 2 Shorts (1 English), Reel, blog link"
                     for i, d in enumerate(days))
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "schedule":
        print(schedule())
    else:
        print(idea(sys.argv[1] if len(sys.argv) > 1 else "AI",
                   int(sys.argv[2]) if len(sys.argv) > 2 else 4))
