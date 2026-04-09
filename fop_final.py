import streamlit as st
import time
import random

# ─── PAGE CONFIG ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Java Collections // LEAKED",
    page_icon="☕",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─── SESSION STATE ────────────────────────────────────────────────────────────
if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = 0
if "quiz_answered" not in st.session_state:
    st.session_state.quiz_answered = {}
if "stack_items" not in st.session_state:
    st.session_state.stack_items = ["Alice: 80→85", "Bob: 70→75"]
if "arraylist_items" not in st.session_state:
    st.session_state.arraylist_items = ["Alice", "Bob", "Charlie", "Diana", "Eve"]
if "hashmap_data" not in st.session_state:
    st.session_state.hashmap_data = {"Alice": 92, "Bob": 78, "Charlie": 85, "Diana": 91, "Eve": 88}

# ─── GLOBAL CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=VT323&family=Orbitron:wght@400;700;900&display=swap');

:root {
    --green: #00ff41;
    --red: #ff003c;
    --yellow: #ffe600;
    --blue: #00b4ff;
    --bg: #050508;
    --panel: #0a0a10;
    --border: #1a1a2e;
    --dim: #2a2a3a;
    --orange: #ff6b00;
    --purple: #aa00ff;
    --cyan: #00ffff;
}

html, body, [class*="css"] {
    background-color: var(--bg) !important;
    color: var(--green) !important;
    font-family: 'Share Tech Mono', monospace !important;
}

#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 0.5rem !important; max-width: 1200px; }

/* ─── ANIMATED BACKGROUND GRID ─── */
body::before {
    content: '';
    position: fixed;
    top: 0; left: 0;
    width: 100%; height: 100%;
    background-image:
        linear-gradient(rgba(0,255,65,0.03) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,255,65,0.03) 1px, transparent 1px);
    background-size: 40px 40px;
    pointer-events: none;
    z-index: 0;
    animation: grid-drift 20s linear infinite;
}
@keyframes grid-drift {
    0% { background-position: 0 0, 0 0; }
    100% { background-position: 0 40px, 40px 0; }
}

/* ─── SCAN LINE OVERLAY ─── */
body::after {
    content: '';
    position: fixed;
    top: 0; left: 0;
    width: 100%; height: 100%;
    background: repeating-linear-gradient(
        0deg, transparent, transparent 3px,
        rgba(0,255,65,0.015) 3px, rgba(0,255,65,0.015) 4px
    );
    pointer-events: none;
    z-index: 0;
}

/* ─── GLITCH TITLE ─── */
.glitch-title {
    font-family: 'Orbitron', monospace;
    font-size: clamp(2rem, 5vw, 4.5rem);
    font-weight: 900;
    color: var(--green);
    text-align: center;
    position: relative;
    letter-spacing: 6px;
    text-transform: uppercase;
    margin-bottom: 0;
    animation: flicker 4s infinite, neon-pulse 2s ease-in-out infinite alternate;
}
.glitch-title::before {
    content: attr(data-text);
    position: absolute;
    top: 0; left: 0; right: 0;
    font-family: 'Orbitron', monospace;
    font-weight: 900;
    color: var(--red);
    animation: glitch-top 3s infinite;
    clip-path: polygon(0 0, 100% 0, 100% 33%, 0 33%);
}
.glitch-title::after {
    content: attr(data-text);
    position: absolute;
    top: 0; left: 0; right: 0;
    font-family: 'Orbitron', monospace;
    font-weight: 900;
    color: var(--blue);
    animation: glitch-bot 3s infinite;
    clip-path: polygon(0 66%, 100% 66%, 100% 100%, 0 100%);
}
@keyframes glitch-top {
    0%,90%,100% { transform: translate(0); opacity: 0; }
    91% { transform: translate(-6px, -2px); opacity: 0.9; }
    93% { transform: translate(4px, 1px); opacity: 0.9; }
    95% { transform: translate(-2px, 0); opacity: 0.9; }
    97% { transform: translate(0); opacity: 0; }
}
@keyframes glitch-bot {
    0%,85%,100% { transform: translate(0); opacity: 0; }
    86% { transform: translate(6px, 2px); opacity: 0.9; }
    88% { transform: translate(-4px, -1px); opacity: 0.9; }
    90% { transform: translate(2px, 0); opacity: 0.9; }
    92% { transform: translate(0); opacity: 0; }
}
@keyframes flicker {
    0%,19%,21%,23%,25%,54%,56%,100% { opacity: 1; }
    20%,22%,24%,55% { opacity: 0.5; }
}
@keyframes neon-pulse {
    from { text-shadow: 0 0 10px var(--green), 0 0 20px var(--green), 0 0 40px var(--green); }
    to   { text-shadow: 0 0 20px var(--green), 0 0 40px var(--green), 0 0 80px var(--green), 0 0 120px var(--green); }
}

.glitch-sub {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.8rem;
    color: var(--red);
    text-align: center;
    letter-spacing: 8px;
    text-transform: uppercase;
    animation: blink 1s step-end infinite;
    margin-top: 4px;
}
@keyframes blink { 50% { opacity: 0; } }

/* ─── HERO STATS BAR ─── */
.hero-stats {
    display: flex;
    justify-content: center;
    gap: 40px;
    margin: 20px 0;
    padding: 16px;
    border-top: 1px solid var(--dim);
    border-bottom: 1px solid var(--dim);
    flex-wrap: wrap;
}
.hero-stat {
    text-align: center;
}
.hero-stat-num {
    font-family: 'Orbitron', monospace;
    font-size: 1.8rem;
    font-weight: 700;
    color: var(--yellow);
    text-shadow: 0 0 10px var(--yellow);
    animation: count-up 2s ease-out;
}
.hero-stat-label {
    font-size: 0.6rem;
    color: var(--dim);
    letter-spacing: 3px;
    text-transform: uppercase;
}
@keyframes count-up { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }

/* ─── LEAKED CODE STRIPS ─── */
.leak-strip {
    background: linear-gradient(90deg, transparent 0%, #001a00 5%, #001a00 95%, transparent 100%);
    border-left: 3px solid var(--green);
    border-right: 3px solid var(--green);
    padding: 10px 20px;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.72rem;
    color: #00ff4199;
    white-space: pre;
    overflow-x: auto;
    margin: 8px 0;
    position: relative;
    animation: leak-glow 4s ease-in-out infinite;
}
.leak-strip::before {
    content: "▶ JAVA_LEAK // CLASSIFIED";
    color: var(--red);
    font-size: 0.6rem;
    letter-spacing: 4px;
    display: block;
    margin-bottom: 4px;
    animation: blink 0.9s step-end infinite;
}
@keyframes leak-glow {
    0%,100% { box-shadow: none; }
    50% { box-shadow: 0 0 15px #00ff4122, inset 0 0 15px #00ff4108; }
}

/* ─── SECTION CARDS ─── */
.collection-card {
    background: var(--panel);
    border: 1px solid var(--dim);
    border-left: 4px solid var(--green);
    padding: 24px;
    margin: 20px 0;
    position: relative;
    overflow: hidden;
    transition: transform 0.3s, box-shadow 0.3s;
}
.collection-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0;
    width: 100%; height: 1px;
    background: linear-gradient(90deg, transparent, var(--green), transparent);
    animation: shimmer-line 3s linear infinite;
}
.collection-card::after {
    content: '';
    position: absolute;
    top: -50%; left: -50%;
    width: 200%; height: 200%;
    background: repeating-linear-gradient(0deg, transparent, transparent 2px, #ffffff03 2px, #ffffff03 4px);
    pointer-events: none;
}
@keyframes shimmer-line {
    0% { transform: translateX(-100%); }
    100% { transform: translateX(100%); }
}
.card-header {
    font-family: 'Orbitron', monospace;
    font-size: 1.5rem;
    font-weight: 700;
    color: var(--yellow);
    letter-spacing: 3px;
    text-shadow: 0 0 10px var(--yellow)66;
}
.card-type-badge {
    display: inline-block;
    background: var(--red);
    color: #000;
    font-size: 0.6rem;
    padding: 3px 10px;
    letter-spacing: 4px;
    font-weight: bold;
    margin-left: 10px;
    vertical-align: middle;
    font-family: 'Share Tech Mono', monospace;
    animation: badge-pulse 2s ease-in-out infinite;
}
@keyframes badge-pulse {
    0%,100% { box-shadow: 0 0 5px var(--red); }
    50% { box-shadow: 0 0 15px var(--red), 0 0 30px var(--red)44; }
}

/* ─── CODE BLOCK ─── */
.java-code {
    background: #020205;
    border: 1px solid #1a1a30;
    border-top: 3px solid var(--green);
    padding: 20px 24px;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.8rem;
    line-height: 1.8;
    color: #00ff41cc;
    overflow-x: auto;
    position: relative;
    white-space: pre;
}
.java-code::before {
    content: '● ● ●';
    display: block;
    color: #333;
    font-size: 0.75rem;
    letter-spacing: 8px;
    margin-bottom: 12px;
    padding-bottom: 10px;
    border-bottom: 1px solid var(--dim);
}
.java-code .kw  { color: var(--blue); font-weight: bold; }
.java-code .cl  { color: var(--yellow); }
.java-code .cm  { color: #4a4a6a; font-style: italic; }
.java-code .st  { color: var(--orange); }
.java-code .num { color: #ff79c6; }
.java-code .ann { color: var(--purple); }

/* ─── VISUAL CONTAINERS ─── */
.viz-box {
    background: #020205;
    border: 1px dashed var(--dim);
    border-top: 2px solid var(--dim);
    padding: 18px;
    margin: 14px 0;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.8rem;
    position: relative;
}
.viz-label {
    color: var(--red);
    font-size: 0.62rem;
    letter-spacing: 5px;
    margin-bottom: 12px;
    text-transform: uppercase;
    animation: blink 2s step-end infinite;
}

/* array slot */
.arr-row { display: flex; gap: 6px; flex-wrap: wrap; margin: 10px 0; }
.arr-slot {
    background: linear-gradient(135deg, #001a00, #002200);
    border: 1px solid var(--green);
    padding: 10px 14px;
    min-width: 55px;
    text-align: center;
    color: var(--green);
    position: relative;
    font-size: 0.8rem;
    transition: all 0.3s;
    animation: slot-appear 0.5s ease-out both;
}
.arr-slot:hover {
    background: #003300;
    transform: translateY(-4px);
    box-shadow: 0 8px 20px var(--green)33;
    border-color: var(--yellow);
    color: var(--yellow);
}
@keyframes slot-appear {
    from { opacity: 0; transform: scale(0.7) rotate(-5deg); }
    to   { opacity: 1; transform: scale(1) rotate(0deg); }
}
.arr-slot .idx {
    position: absolute;
    top: -16px; left: 50%;
    transform: translateX(-50%);
    font-size: 0.52rem;
    color: #444;
}
.arr-slot.highlight {
    border-color: var(--yellow);
    color: var(--yellow);
    background: linear-gradient(135deg, #1a1400, #2a2000);
    box-shadow: 0 0 12px var(--yellow)44;
    animation: slot-appear 0.5s ease-out both, highlight-pulse 2s ease-in-out infinite;
}
@keyframes highlight-pulse {
    0%,100% { box-shadow: 0 0 12px var(--yellow)44; }
    50% { box-shadow: 0 0 25px var(--yellow)88; }
}
.arr-slot.removed {
    border-color: var(--red);
    color: var(--red);
    background: #1a0000;
    text-decoration: line-through;
    opacity: 0.5;
}

/* linked list node */
.ll-row { display: flex; align-items: center; gap: 0; flex-wrap: wrap; margin: 8px 0; }
.ll-node {
    background: linear-gradient(135deg, #00001a, #000025);
    border: 1px solid var(--blue);
    padding: 10px 16px;
    color: var(--blue);
    font-size: 0.8rem;
    white-space: nowrap;
    transition: all 0.3s;
    position: relative;
}
.ll-node:hover { background: #00003a; box-shadow: 0 0 15px var(--blue)44; transform: translateY(-2px); }
.ll-node.head { border-color: var(--yellow); color: var(--yellow); background: linear-gradient(135deg, #1a1400, #2a2000); }
.ll-arrow {
    color: var(--blue);
    font-size: 1.2rem;
    padding: 0 6px;
    animation: arrow-flow 1.5s ease-in-out infinite;
}
@keyframes arrow-flow {
    0%,100% { opacity: 0.4; transform: translateX(0); }
    50% { opacity: 1; transform: translateX(3px); }
}
.ll-null {
    color: var(--red);
    font-size: 0.72rem;
    padding: 6px 10px;
    border: 1px dashed var(--red);
    animation: blink 2s step-end infinite;
}

/* map entry */
.map-row {
    display: flex; gap: 0; margin: 5px 0; align-items: stretch;
    animation: map-slide 0.4s ease-out both;
    transition: transform 0.2s;
}
.map-row:hover { transform: translateX(8px); }
@keyframes map-slide {
    from { opacity: 0; transform: translateX(-20px); }
    to   { opacity: 1; transform: translateX(0); }
}
.map-key {
    background: linear-gradient(135deg, #1a0000, #250000);
    border: 1px solid var(--red);
    padding: 8px 16px;
    color: var(--red);
    font-size: 0.8rem;
    min-width: 80px;
    text-align: center;
}
.map-arrow {
    color: var(--dim);
    padding: 8px 8px;
    font-size: 1rem;
    border-top: 1px solid var(--dim);
    border-bottom: 1px solid var(--dim);
    background: #0a0a0a;
}
.map-val {
    background: linear-gradient(135deg, #001a00, #002200);
    border: 1px solid var(--green);
    border-left: none;
    padding: 8px 16px;
    color: var(--green);
    font-size: 0.8rem;
    flex: 1;
}
.map-val.rank1 { border-color: var(--yellow); color: var(--yellow); background: linear-gradient(135deg, #1a1400, #2a2000); }

/* set item */
.set-row { display: flex; gap: 10px; flex-wrap: wrap; margin: 10px 0; }
.set-item {
    background: linear-gradient(135deg, #0a001a, #120025);
    border: 1px solid var(--purple);
    padding: 8px 16px;
    color: #cc55ff;
    font-size: 0.8rem;
    animation: float-bob 3s ease-in-out infinite;
    transition: all 0.3s;
}
.set-item:hover { box-shadow: 0 0 20px var(--purple)66; transform: scale(1.05); }
.set-item:nth-child(2) { animation-delay: 0.5s; }
.set-item:nth-child(3) { animation-delay: 1s; }
@keyframes float-bob {
    0%,100% { transform: translateY(0); }
    50% { transform: translateY(-5px); }
}
.set-item.dup-strike {
    text-decoration: line-through;
    opacity: 0.3;
    border-style: dashed;
    border-color: var(--red);
    color: var(--red);
    animation: shake-die 0.5s ease-in-out;
}
@keyframes shake-die {
    0%,100% { transform: translateX(0); }
    20% { transform: translateX(-6px) rotate(-2deg); }
    40% { transform: translateX(6px) rotate(2deg); }
    60% { transform: translateX(-4px); }
    80% { transform: translateX(4px); }
}

/* stack */
.stack-col { display: inline-flex; flex-direction: column-reverse; gap: 4px; min-width: 220px; }
.stack-item {
    background: linear-gradient(135deg, #001a1a, #002525);
    border: 1px solid var(--blue);
    padding: 9px 20px;
    color: var(--blue);
    font-size: 0.78rem;
    text-align: center;
    transition: all 0.3s;
    animation: stack-push 0.4s ease-out both;
}
.stack-item:hover { background: #003030; transform: scaleX(1.03); box-shadow: 0 0 10px var(--blue)33; }
@keyframes stack-push {
    from { opacity: 0; transform: translateY(-20px) scale(0.95); }
    to   { opacity: 1; transform: translateY(0) scale(1); }
}
.stack-item.top {
    border-color: var(--yellow);
    color: var(--yellow);
    background: linear-gradient(135deg, #1a1400, #252000);
    box-shadow: 0 0 15px var(--yellow)44;
    animation: stack-push 0.4s ease-out both, top-glow 2s ease-in-out infinite;
}
@keyframes top-glow {
    0%,100% { box-shadow: 0 0 10px var(--yellow)44; }
    50% { box-shadow: 0 0 25px var(--yellow)88, 0 0 40px var(--yellow)22; }
}

/* ─── HIERARCHY TREE ─── */
.tree-container { padding: 10px 0; overflow-x: auto; }
.tree-level { display: flex; justify-content: center; gap: 12px; flex-wrap: wrap; margin: 6px 0; }
.tree-node {
    display: inline-block;
    padding: 6px 14px;
    font-size: 0.72rem;
    cursor: default;
    transition: all 0.25s;
    position: relative;
    font-family: 'Share Tech Mono', monospace;
}
.tree-node:hover { transform: scale(1.08); z-index: 10; }
.tree-node.interface { border: 2px solid var(--yellow); color: var(--yellow); background: #1a1400; font-style: italic; }
.tree-node.interface:hover { box-shadow: 0 0 20px var(--yellow)66; }
.tree-node.abstract  { border: 1px solid var(--blue);   color: var(--blue);   background: #00001a; }
.tree-node.abstract:hover { box-shadow: 0 0 20px var(--blue)66; }
.tree-node.impl      { border: 1px solid var(--green);  color: var(--green);  background: #001500; }
.tree-node.impl:hover { box-shadow: 0 0 20px var(--green)66; }
.tree-node.map-impl  { border: 1px solid var(--red);    color: var(--red);    background: #1a0000; }
.tree-node.map-impl:hover { box-shadow: 0 0 20px var(--red)66; }
.tree-connector { text-align: center; color: #333; font-size: 0.75rem; line-height: 1; margin: 2px 0; }

/* ─── COMPARISON TABLE ─── */
.comp-table { width: 100%; border-collapse: collapse; font-size: 0.75rem; margin: 14px 0; }
.comp-table th {
    background: #0a0a15;
    color: var(--yellow);
    padding: 12px 14px;
    text-align: left;
    border: 1px solid var(--dim);
    letter-spacing: 2px;
    font-family: 'Orbitron', monospace;
    font-size: 0.75rem;
}
.comp-table td {
    padding: 9px 14px;
    border: 1px solid var(--dim);
    color: #888;
    transition: all 0.2s;
}
.comp-table tr:hover td { background: #0a1500 !important; color: var(--green) !important; }
.comp-table .yes { color: var(--green); font-weight: bold; }
.comp-table .no  { color: var(--red); }
.comp-table .row-highlight td { background: #080f00 !important; }
.comp-table td:first-child { color: var(--cyan); font-weight: bold; }

/* ─── DEMO OUTPUT ─── */
.demo-output {
    background: #000005;
    border: 2px solid var(--green);
    padding: 24px 20px 20px;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.8rem;
    color: var(--green);
    min-height: 220px;
    white-space: pre-wrap;
    line-height: 1.9;
    position: relative;
    box-shadow: 0 0 40px var(--green)11, inset 0 0 40px #00000044;
}
.demo-output::before {
    content: '● ● ●  TERMINAL v2.0  //  JDK 17+';
    display: block;
    color: #333;
    font-size: 0.65rem;
    letter-spacing: 4px;
    margin-bottom: 12px;
    padding-bottom: 10px;
    border-bottom: 1px solid #1a1a2e;
}
.demo-output .prompt    { color: var(--red); }
.demo-output .out-line  { color: #00ff41cc; }
.demo-output .separator { color: var(--dim); }
.demo-output .success   { color: var(--yellow); font-weight: bold; }
.demo-output .rank1     { color: var(--yellow); }
.demo-output .info      { color: var(--blue); }

/* ─── QUIZ ─── */
.quiz-card {
    background: #080808;
    border: 1px solid var(--purple);
    border-top: 3px solid var(--purple);
    padding: 20px;
    margin: 12px 0;
    position: relative;
    overflow: hidden;
}
.quiz-card::before {
    content: '⚡ QUIZ //';
    color: var(--purple);
    font-size: 0.6rem;
    letter-spacing: 5px;
    display: block;
    margin-bottom: 10px;
}
.quiz-q { color: var(--cyan); font-size: 0.88rem; line-height: 1.6; margin-bottom: 14px; }
.score-display {
    background: #0a000f;
    border: 1px solid var(--purple);
    padding: 14px 20px;
    text-align: center;
    font-family: 'Orbitron', monospace;
}

/* ─── INTERACTIVE DEMO ─── */
.interactive-box {
    background: #050510;
    border: 1px solid var(--blue);
    border-top: 3px solid var(--blue);
    padding: 20px;
    margin: 14px 0;
}
.interactive-box::before {
    content: '▶ LIVE DEMO //';
    color: var(--blue);
    font-size: 0.6rem;
    letter-spacing: 5px;
    display: block;
    margin-bottom: 12px;
}

/* ─── SECTION DIVIDER ─── */
.divider { border: none; border-top: 1px solid var(--dim); margin: 36px 0; }
.divider-label {
    color: var(--red);
    font-size: 0.62rem;
    letter-spacing: 6px;
    text-align: center;
    margin: -10px auto 22px;
    background: var(--bg);
    display: table;
    padding: 0 16px;
    text-transform: uppercase;
}

/* ─── INFO PANELS ─── */
.info-panel {
    background: #050510;
    border-left: 3px solid var(--cyan);
    padding: 14px 18px;
    margin: 12px 0;
    font-size: 0.8rem;
    line-height: 1.8;
    color: #aaa;
}
.warn-panel {
    background: #0a0500;
    border-left: 3px solid var(--orange);
    padding: 14px 18px;
    margin: 12px 0;
    font-size: 0.8rem;
    line-height: 1.8;
    color: #aaa;
}
.warn-panel::before { content: '⚠ '; color: var(--orange); }

/* ─── BUTTONS ─── */
.stButton > button {
    background: transparent !important;
    border: 1px solid var(--green) !important;
    color: var(--green) !important;
    font-family: 'Share Tech Mono', monospace !important;
    letter-spacing: 3px !important;
    text-transform: uppercase !important;
    transition: all 0.25s !important;
    border-radius: 0 !important;
    font-size: 0.75rem !important;
}
.stButton > button:hover {
    background: var(--green) !important;
    color: #000 !important;
    box-shadow: 0 0 25px var(--green)88, 0 0 50px var(--green)33 !important;
    transform: translateY(-2px) !important;
}
.stButton > button[kind="primary"] {
    border-color: var(--yellow) !important;
    border-width: 2px !important;
    color: var(--yellow) !important;
}
.stButton > button[kind="primary"]:hover {
    background: var(--yellow) !important;
    color: #000 !important;
    box-shadow: 0 0 25px var(--yellow)88 !important;
}

/* ─── TABS ─── */
.stTabs [data-baseweb="tab-list"] { background: var(--bg) !important; gap: 2px; }
.stTabs [data-baseweb="tab"] {
    background: var(--panel) !important;
    color: var(--dim) !important;
    font-family: 'Share Tech Mono', monospace !important;
    border: 1px solid var(--dim) !important;
    border-radius: 0 !important;
    padding: 8px 20px !important;
    letter-spacing: 2px !important;
    font-size: 0.72rem !important;
    transition: all 0.2s !important;
}
.stTabs [aria-selected="true"] {
    background: #001a00 !important;
    color: var(--green) !important;
    border-color: var(--green) !important;
    border-bottom: 2px solid var(--green) !important;
}

/* ─── INPUTS ─── */
.stSelectbox > div > div, .stTextInput > div > div > input {
    background: var(--panel) !important;
    border: 1px solid var(--dim) !important;
    border-radius: 0 !important;
    color: var(--green) !important;
    font-family: 'Share Tech Mono', monospace !important;
}
.stTextInput > div > div > input:focus {
    border-color: var(--green) !important;
    box-shadow: 0 0 10px var(--green)33 !important;
}
label, .stRadio label span { color: var(--green) !important; font-family: 'Share Tech Mono', monospace !important; font-size: 0.8rem !important; }

/* ─── EXPANDER ─── */
details > summary {
    background: var(--panel) !important;
    color: var(--green) !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.78rem !important;
    letter-spacing: 2px !important;
    border: 1px solid var(--dim) !important;
    border-radius: 0 !important;
    cursor: pointer;
}
.streamlit-expanderHeader {
    color: var(--green) !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.78rem !important;
    letter-spacing: 2px !important;
}

/* ─── METRICS ─── */
[data-testid="stMetric"] { background: var(--panel) !important; border: 1px solid var(--dim) !important; }
[data-testid="stMetricLabel"] { color: #555 !important; font-family: 'Share Tech Mono', monospace !important; font-size: 0.65rem !important; letter-spacing: 3px !important; }
[data-testid="stMetricValue"] { color: var(--yellow) !important; font-family: 'Orbitron', monospace !important; }

/* ─── PROGRESS BAR ─── */
.stProgress > div > div { background: linear-gradient(90deg, var(--green), var(--cyan)) !important; border-radius: 0 !important; }
.stProgress > div { background: var(--dim) !important; border-radius: 0 !important; }

/* ─── FOOTER ─── */
.footer-box {
    text-align: center;
    color: #2a2a3a;
    font-size: 0.65rem;
    letter-spacing: 4px;
    padding: 30px 0 50px;
    border-top: 1px solid #111;
    margin-top: 40px;
}
</style>
""", unsafe_allow_html=True)


# ─── HELPERS ──────────────────────────────────────────────────────────────────
def leak(code_lines):
    code = "\n".join(code_lines)
    st.markdown(f'<div class="leak-strip">{code}</div>', unsafe_allow_html=True)

def section_div(label):
    st.markdown(f'<hr class="divider"/><div class="divider-label">// {label} //</div>', unsafe_allow_html=True)

def java_code_block(html_code):
    st.markdown(f'<div class="java-code">{html_code}</div>', unsafe_allow_html=True)

def info(content):
    st.markdown(f'<div class="info-panel">{content}</div>', unsafe_allow_html=True)

def warn(content):
    st.markdown(f'<div class="warn-panel">{content}</div>', unsafe_allow_html=True)


# ─── JAVA CODE STRINGS ────────────────────────────────────────────────────────
ARRAYLIST_CODE = """<span class="cm">// ArrayList — Dynamic resizable array for student names</span>
<span class="kw">import</span> java.util.ArrayList;
<span class="kw">import</span> java.util.Collections;

<span class="kw">public class</span> <span class="cl">CollegeArrayList</span> {
    <span class="kw">public static void</span> main(String[] args) {
        ArrayList&lt;String&gt; students = <span class="kw">new</span> <span class="cl">ArrayList</span>&lt;&gt;();

        <span class="cm">// Add students in enrollment order</span>
        students.add(<span class="st">"Alice"</span>);
        students.add(<span class="st">"Bob"</span>);
        students.add(<span class="st">"Charlie"</span>);
        students.add(<span class="st">"Diana"</span>);
        students.add(<span class="st">"Eve"</span>);

        System.out.println(<span class="st">"Roster: "</span> + students);

        <span class="cm">// O(1) random access by index</span>
        System.out.println(<span class="st">"First: "</span> + students.get(<span class="num">0</span>));
        System.out.println(<span class="st">"Last:  "</span> + students.get(students.size() - <span class="num">1</span>));

        <span class="cm">// O(n) removal — elements shift left</span>
        students.remove(<span class="st">"Bob"</span>);
        System.out.println(<span class="st">"After removal: "</span> + students);

        <span class="cm">// Sort alphabetically</span>
        Collections.sort(students);
        System.out.println(<span class="st">"Sorted: "</span> + students);

        <span class="cm">// Enhanced for-loop (uses Iterator internally)</span>
        <span class="kw">for</span> (String name : students) {
            System.out.println(<span class="st">"  → "</span> + name);
        }
    }
}"""

LINKEDLIST_CODE = """<span class="cm">// LinkedList — Doubly-linked node chain for exam queue</span>
<span class="kw">import</span> java.util.LinkedList;

<span class="kw">public class</span> <span class="cl">CollegeLinkedList</span> {
    <span class="kw">public static void</span> main(String[] args) {
        LinkedList&lt;String&gt; queue = <span class="kw">new</span> <span class="cl">LinkedList</span>&lt;&gt;();

        <span class="cm">// Students join queue at the back — O(1)</span>
        queue.addLast(<span class="st">"Alice"</span>);
        queue.addLast(<span class="st">"Bob"</span>);
        queue.addLast(<span class="st">"Charlie"</span>);

        <span class="cm">// VIP student jumps to front — O(1)</span>
        queue.addFirst(<span class="st">"VIP_Student"</span>);

        System.out.println(<span class="st">"Queue:  "</span> + queue);
        System.out.println(<span class="st">"Head:   "</span> + queue.peekFirst());
        System.out.println(<span class="st">"Tail:   "</span> + queue.peekLast());

        <span class="cm">// Admit students FIFO — O(1) each</span>
        <span class="kw">while</span> (!queue.isEmpty()) {
            System.out.println(<span class="st">"Admitting: "</span> + queue.pollFirst());
        }
    }
}"""

HASHMAP_CODE = """<span class="cm">// HashMap — Hash table: studentName → marks</span>
<span class="kw">import</span> java.util.HashMap;
<span class="kw">import</span> java.util.Map;

<span class="kw">public class</span> <span class="cl">CollegeHashMap</span> {
    <span class="kw">public static void</span> main(String[] args) {
        HashMap&lt;String, Integer&gt; marks = <span class="kw">new</span> <span class="cl">HashMap</span>&lt;&gt;();

        <span class="cm">// Store marks — O(1) average per put()</span>
        marks.put(<span class="st">"Alice"</span>,   <span class="num">92</span>);
        marks.put(<span class="st">"Bob"</span>,     <span class="num">78</span>);
        marks.put(<span class="st">"Charlie"</span>, <span class="num">85</span>);
        marks.put(<span class="st">"Diana"</span>,   <span class="num">91</span>);
        marks.put(<span class="st">"Eve"</span>,     <span class="num">88</span>);

        <span class="cm">// Fast O(1) lookup</span>
        System.out.println(<span class="st">"Alice: "</span> + marks.get(<span class="st">"Alice"</span>));

        <span class="cm">// Update a value</span>
        marks.put(<span class="st">"Bob"</span>, <span class="num">82</span>);  <span class="cm">// overwrite</span>

        <span class="cm">// Safe lookup with default</span>
        <span class="kw">int</span> score = marks.getOrDefault(<span class="st">"Zara"</span>, <span class="num">0</span>);

        <span class="cm">// Iterate all key-value pairs</span>
        <span class="kw">for</span> (Map.Entry&lt;String, Integer&gt; e : marks.entrySet()) {
            System.out.println(e.getKey() + <span class="st">" → "</span> + e.getValue());
        }
    }
}"""

TREEMAP_CODE = """<span class="cm">// TreeMap — Red-Black Tree: sorted leaderboard</span>
<span class="kw">import</span> java.util.TreeMap;
<span class="kw">import</span> java.util.Collections;
<span class="kw">import</span> java.util.Map;

<span class="kw">public class</span> <span class="cl">CollegeTreeMap</span> {
    <span class="kw">public static void</span> main(String[] args) {
        <span class="cm">// reverseOrder() → highest mark first</span>
        TreeMap&lt;Integer, String&gt; leaderboard =
            <span class="kw">new</span> <span class="cl">TreeMap</span>&lt;&gt;(Collections.reverseOrder());

        leaderboard.put(<span class="num">92</span>, <span class="st">"Alice"</span>);
        leaderboard.put(<span class="num">78</span>, <span class="st">"Bob"</span>);
        leaderboard.put(<span class="num">85</span>, <span class="st">"Charlie"</span>);
        leaderboard.put(<span class="num">91</span>, <span class="st">"Diana"</span>);
        leaderboard.put(<span class="num">88</span>, <span class="st">"Eve"</span>);

        <span class="cm">// Always sorted — O(log n) per operation</span>
        System.out.println(<span class="st">"Top scorer: "</span> + leaderboard.firstKey());

        <span class="kw">int</span> rank = <span class="num">1</span>;
        <span class="kw">for</span> (Map.Entry&lt;Integer, String&gt; e : leaderboard.entrySet()) {
            System.out.printf(<span class="st">"Rank %d: %s (%d)%n"</span>,
                rank++, e.getValue(), e.getKey());
        }
    }
}"""

HASHSET_CODE = """<span class="cm">// HashSet — Unique subject enrollment (no duplicates)</span>
<span class="kw">import</span> java.util.HashSet;
<span class="kw">import</span> java.util.Arrays;

<span class="kw">public class</span> <span class="cl">CollegeHashSet</span> {
    <span class="kw">public static void</span> main(String[] args) {
        HashSet&lt;String&gt; enrolled = <span class="kw">new</span> <span class="cl">HashSet</span>&lt;&gt;();

        enrolled.add(<span class="st">"Math"</span>);
        enrolled.add(<span class="st">"Physics"</span>);
        enrolled.add(<span class="st">"CS"</span>);
        enrolled.add(<span class="st">"Math"</span>);    <span class="cm">// IGNORED — already exists</span>

        System.out.println(<span class="st">"Subjects: "</span> + enrolled);
        System.out.println(<span class="st">"Count:    "</span> + enrolled.size()); <span class="cm">// 3</span>

        <span class="cm">// O(1) membership check</span>
        System.out.println(enrolled.contains(<span class="st">"CS"</span>));   <span class="cm">// true</span>
        System.out.println(enrolled.contains(<span class="st">"Geo"</span>));  <span class="cm">// false</span>

        <span class="cm">// Remove a subject</span>
        enrolled.remove(<span class="st">"Physics"</span>);
        System.out.println(<span class="st">"After drop: "</span> + enrolled);
    }
}"""

STACK_CODE = """<span class="cm">// Stack — LIFO undo history for grade edits</span>
<span class="kw">import</span> java.util.ArrayDeque;
<span class="kw">import</span> java.util.Deque;

<span class="kw">public class</span> <span class="cl">CollegeStack</span> {
    <span class="kw">public static void</span> main(String[] args) {
        <span class="cm">// Modern best practice: use Deque as Stack</span>
        Deque&lt;String&gt; history = <span class="kw">new</span> <span class="cl">ArrayDeque</span>&lt;&gt;();

        <span class="cm">// Admin applies grade edits — push O(1)</span>
        history.push(<span class="st">"Alice: 80 → 85"</span>);
        history.push(<span class="st">"Bob: 70 → 75"</span>);
        history.push(<span class="st">"Charlie: 60 → 90"</span>);

        <span class="cm">// Peek at latest without removing</span>
        System.out.println(<span class="st">"Latest: "</span> + history.peek());

        <span class="cm">// Undo — pop LIFO O(1)</span>
        System.out.println(<span class="st">"Undoing: "</span> + history.pop());
        System.out.println(<span class="st">"Now top: "</span> + history.peek());
        System.out.println(<span class="st">"Remaining: "</span> + history.size());
    }
}"""

DEMO_FULL_CODE = """<span class="cm">// ══════════════════════════════════════════════════════════
// COLLEGE STUDENT MANAGEMENT SYSTEM — All 5 Collections
// ══════════════════════════════════════════════════════════</span>
<span class="kw">import</span> java.util.*;

<span class="kw">public class</span> <span class="cl">CollegeManagementSystem</span> {

    <span class="kw">public static void</span> main(String[] args) {

        <span class="cm">// ── 1. ArrayList: ordered enrollment roster ──</span>
        ArrayList&lt;String&gt; roster = <span class="kw">new</span> <span class="cl">ArrayList</span>&lt;&gt;(
            Arrays.asList(<span class="st">"Alice"</span>, <span class="st">"Bob"</span>, <span class="st">"Charlie"</span>, <span class="st">"Diana"</span>, <span class="st">"Eve"</span>)
        );
        System.out.println(<span class="st">"[ROSTER]  "</span> + roster);

        <span class="cm">// ── 2. HashMap: name → marks lookup ──</span>
        HashMap&lt;String, Integer&gt; marks = <span class="kw">new</span> <span class="cl">HashMap</span>&lt;&gt;();
        marks.put(<span class="st">"Alice"</span>, <span class="num">92</span>);  marks.put(<span class="st">"Bob"</span>, <span class="num">78</span>);
        marks.put(<span class="st">"Charlie"</span>, <span class="num">85</span>); marks.put(<span class="st">"Diana"</span>, <span class="num">91</span>);
        marks.put(<span class="st">"Eve"</span>, <span class="num">88</span>);
        System.out.println(<span class="st">"[LOOKUP]  Alice → "</span> + marks.get(<span class="st">"Alice"</span>));

        <span class="cm">// ── 3. TreeMap: sorted leaderboard ──</span>
        TreeMap&lt;Integer, String&gt; board =
            <span class="kw">new</span> <span class="cl">TreeMap</span>&lt;&gt;(Collections.reverseOrder());
        <span class="kw">for</span> (Map.Entry&lt;String, Integer&gt; e : marks.entrySet())
            board.put(e.getValue(), e.getKey());
        System.out.println(<span class="st">"[LEADER]  "</span>);
        <span class="kw">int</span> rank = <span class="num">1</span>;
        <span class="kw">for</span> (Map.Entry&lt;Integer, String&gt; e : board.entrySet())
            System.out.printf(<span class="st">"          Rank %d: %s (%d)%n"</span>, rank++, e.getValue(), e.getKey());

        <span class="cm">// ── 4. HashSet: unique subjects, no dups ──</span>
        HashSet&lt;String&gt; subjects = <span class="kw">new</span> <span class="cl">HashSet</span>&lt;&gt;(
            Arrays.asList(<span class="st">"Math"</span>, <span class="st">"Physics"</span>, <span class="st">"CS"</span>, <span class="st">"Math"</span>)
        );
        System.out.println(<span class="st">"[SUBJECTS]"</span> + subjects + <span class="st">" size="</span> + subjects.size());

        <span class="cm">// ── 5. Stack (Deque): undo grade edits ──</span>
        Deque&lt;String&gt; undo = <span class="kw">new</span> <span class="cl">ArrayDeque</span>&lt;&gt;();
        undo.push(<span class="st">"Bob: 70→78"</span>);
        undo.push(<span class="st">"Eve: 80→88"</span>);
        System.out.println(<span class="st">"[UNDO]    Last: "</span> + undo.peek());
        System.out.println(<span class="st">"[UNDO]    Roll: "</span> + undo.pop());
        System.out.println(<span class="st">"[DONE]    All collections operational ✓"</span>);
    }
}"""

ITERATOR_CODE = """<span class="cm">// Iterator Pattern — safe traversal & removal</span>
<span class="kw">import</span> java.util.*;

<span class="kw">public class</span> <span class="cl">IteratorDemo</span> {
    <span class="kw">public static void</span> main(String[] args) {
        ArrayList&lt;String&gt; students = <span class="kw">new</span> <span class="cl">ArrayList</span>&lt;&gt;(
            Arrays.asList(<span class="st">"Alice"</span>, <span class="st">"Bob"</span>, <span class="st">"Charlie"</span>, <span class="st">"Diana"</span>)
        );

        <span class="cm">// Get an Iterator explicitly</span>
        Iterator&lt;String&gt; it = students.iterator();
        <span class="kw">while</span> (it.hasNext()) {
            String s = it.next();
            <span class="kw">if</span> (s.startsWith(<span class="st">"B"</span>)) {
                it.remove(); <span class="cm">// Safe removal during iteration</span>
            }
        }
        System.out.println(students); <span class="cm">// [Alice, Charlie, Diana]</span>

        <span class="cm">// ListIterator — bidirectional traversal</span>
        ListIterator&lt;String&gt; lit = students.listIterator(students.size());
        System.out.print(<span class="st">"Reverse: "</span>);
        <span class="kw">while</span> (lit.hasPrevious()) {
            System.out.print(lit.previous() + <span class="st">" "</span>);
        }
    }
}"""

COLLECTIONS_UTIL_CODE = """<span class="cm">// Collections utility class — algorithms on collections</span>
<span class="kw">import</span> java.util.*;

<span class="kw">public class</span> <span class="cl">CollectionsUtilDemo</span> {
    <span class="kw">public static void</span> main(String[] args) {
        ArrayList&lt;Integer&gt; marks =
            <span class="kw">new</span> <span class="cl">ArrayList</span>&lt;&gt;(Arrays.asList(<span class="num">85</span>, <span class="num">92</span>, <span class="num">78</span>, <span class="num">91</span>, <span class="num">88</span>));

        <span class="cm">// Sort ascending</span>
        Collections.sort(marks);
        System.out.println(<span class="st">"Sorted:  "</span> + marks);

        <span class="cm">// Reverse — descending</span>
        Collections.reverse(marks);
        System.out.println(<span class="st">"Reversed:"</span> + marks);

        <span class="cm">// Min, Max — O(n) scan</span>
        System.out.println(<span class="st">"Min: "</span> + Collections.min(marks));
        System.out.println(<span class="st">"Max: "</span> + Collections.max(marks));

        <span class="cm">// Shuffle — random order</span>
        Collections.shuffle(marks);
        System.out.println(<span class="st">"Shuffled:"</span> + marks);

        <span class="cm">// Fill — replace all</span>
        Collections.fill(marks, <span class="num">0</span>);
        System.out.println(<span class="st">"Filled:  "</span> + marks);
    }
}"""


# ─── DEMO SIMULATION ──────────────────────────────────────────────────────────
def run_demo():
    steps = [
        ("prompt",    "$ javac CollegeManagementSystem.java"),
        ("prompt",    "$ java  CollegeManagementSystem"),
        ("separator", "─" * 55),
        ("info",      "[INIT]    Loading java.util collections..."),
        ("separator", "─" * 55),
        ("out-line",  "[ROSTER]  [Alice, Bob, Charlie, Diana, Eve]"),
        ("out-line",  "          ↳ ArrayList — 5 students, insertion order preserved"),
        ("separator", "─" * 55),
        ("out-line",  "[LOOKUP]  Alice → 92"),
        ("out-line",  "          ↳ HashMap.get() — O(1) average, hash computed"),
        ("separator", "─" * 55),
        ("out-line",  "[LEADER]  "),
        ("rank1",     "          Rank 1: Alice   (92)  ★"),
        ("out-line",  "          Rank 2: Diana   (91)"),
        ("out-line",  "          Rank 3: Eve     (88)"),
        ("out-line",  "          Rank 4: Charlie (85)"),
        ("out-line",  "          Rank 5: Bob     (78)"),
        ("out-line",  "          ↳ TreeMap (reverseOrder) — Red-Black Tree, O(log n)"),
        ("separator", "─" * 55),
        ("out-line",  "[SUBJECTS][CS, Math, Physics]  size=3"),
        ("out-line",  "          ↳ HashSet — duplicate 'Math' silently dropped"),
        ("separator", "─" * 55),
        ("out-line",  "[UNDO]    Last: Eve: 80→88"),
        ("out-line",  "[UNDO]    Roll: Eve: 80→88  ← LIFO popped"),
        ("separator", "─" * 55),
        ("success",   "[DONE]    All collections operational ✓"),
        ("success",   "          Runtime: 0.041s  |  Memory: 8.2MB  |  JDK 17"),
    ]
    ph = st.empty()
    lines = []
    for kind, text in steps:
        css = "prompt" if kind == "prompt" else ("out-line" if kind == "out-line" else kind)
        lines.append(f'<span class="{css}">{text}</span>')
        ph.markdown(
            '<div class="demo-output">' + "\n".join(lines) + "</div>",
            unsafe_allow_html=True
        )
        time.sleep(0.28)


# ─── QUIZ DATA ────────────────────────────────────────────────────────────────
QUIZ = [
    {
        "q": "Q1: Which collection preserves INSERTION ORDER and allows DUPLICATES?",
        "options": ["A) HashSet", "B) ArrayList", "C) HashMap", "D) TreeMap"],
        "answer": "B) ArrayList",
        "explain": "ArrayList is a List backed by a dynamic array. It preserves insertion order and allows duplicate elements."
    },
    {
        "q": "Q2: You need O(1) average lookup by student name. Which do you pick?",
        "options": ["A) TreeMap", "B) LinkedList", "C) HashMap", "D) Stack"],
        "answer": "C) HashMap",
        "explain": "HashMap uses a hash function to achieve O(1) average time for get() and put(). TreeMap is O(log n)."
    },
    {
        "q": "Q3: Which collection uses a RED-BLACK TREE internally?",
        "options": ["A) HashMap", "B) HashSet", "C) ArrayList", "D) TreeMap"],
        "answer": "D) TreeMap",
        "explain": "TreeMap is backed by a self-balancing Red-Black Tree, guaranteeing O(log n) operations and sorted key order."
    },
    {
        "q": "Q4: What is the time complexity of ArrayList.get(index)?",
        "options": ["A) O(n)", "B) O(log n)", "C) O(1)", "D) O(n²)"],
        "answer": "C) O(1)",
        "explain": "ArrayList is backed by an array, so index-based access is direct and constant time O(1)."
    },
    {
        "q": "Q5: Which collection is BEST for implementing UNDO functionality?",
        "options": ["A) HashSet", "B) HashMap", "C) ArrayList", "D) Stack / Deque"],
        "answer": "D) Stack / Deque",
        "explain": "Stack (LIFO) is ideal for undo: the last operation pushed is the first one popped when undoing."
    },
]


# ═══════════════════════════════════════════════════════════════════════════════
# ─── PAGE CONTENT ─────────────────────────────────────────────────────────────
# ═══════════════════════════════════════════════════════════════════════════════

# ── HERO ──────────────────────────────────────────────────────────────────────
leak([
    "import java.util.ArrayList; import java.util.HashMap; import java.util.TreeMap;",
    "import java.util.HashSet;   import java.util.Deque;   import java.util.LinkedList;",
])

st.markdown(
    '<h1 class="glitch-title" data-text="☕ JAVA COLLECTIONS">☕ JAVA COLLECTIONS</h1>',
    unsafe_allow_html=True
)
st.markdown(
    '<p class="glitch-sub">⚠ source code leaking ⚠ edu-mode: ON ⚠ do not close</p>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="hero-stats">
  <div class="hero-stat">
    <div class="hero-stat-num">6</div>
    <div class="hero-stat-label">Collections Covered</div>
  </div>
  <div class="hero-stat">
    <div class="hero-stat-num">5</div>
    <div class="hero-stat-label">Live Demos</div>
  </div>
  <div class="hero-stat">
    <div class="hero-stat-num">5</div>
    <div class="hero-stat-label">Quiz Questions</div>
  </div>
  <div class="hero-stat">
    <div class="hero-stat-num">JDK17</div>
    <div class="hero-stat-label">Target Version</div>
  </div>
</div>
""", unsafe_allow_html=True)


# ── WHAT IS THE COLLECTION FRAMEWORK ─────────────────────────────────────────
section_div("WHAT IS THE COLLECTION FRAMEWORK")

st.markdown("""
<div class="collection-card">
<div class="card-header">COLLECTION FRAMEWORK <span class="card-type-badge">java.util</span></div>
<p style="color:#999; line-height:1.9; margin-top:14px; font-size:0.85rem;">
The <span style="color:var(--yellow)">Java Collections Framework (JCF)</span> is a unified architecture introduced in JDK 1.2.
It provides a set of <span style="color:var(--green)">interfaces, implementations,</span> and
<span style="color:var(--blue)">algorithms</span> for storing, retrieving, and manipulating groups of objects —
eliminating the need to write custom data structures from scratch.
</p>
<div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(170px,1fr)); gap:14px; margin-top:18px;">
  <div style="border:1px solid var(--green); padding:14px; text-align:center; background:#001500; transition:all 0.3s;">
    <div style="color:var(--green); font-size:1.6rem; font-family:'Orbitron',monospace; font-weight:700;">LIST</div>
    <div style="color:#555; font-size:0.7rem; margin-top:4px;">Ordered, allows duplicates<br>ArrayList · LinkedList</div>
  </div>
  <div style="border:1px solid var(--blue); padding:14px; text-align:center; background:#00001a; transition:all 0.3s;">
    <div style="color:var(--blue); font-size:1.6rem; font-family:'Orbitron',monospace; font-weight:700;">MAP</div>
    <div style="color:#555; font-size:0.7rem; margin-top:4px;">Key → Value pairs<br>HashMap · TreeMap</div>
  </div>
  <div style="border:1px solid #aa00ff; padding:14px; text-align:center; background:#0a001a; transition:all 0.3s;">
    <div style="color:#cc55ff; font-size:1.6rem; font-family:'Orbitron',monospace; font-weight:700;">SET</div>
    <div style="color:#555; font-size:0.7rem; margin-top:4px;">Unique elements only<br>HashSet · TreeSet</div>
  </div>
  <div style="border:1px solid var(--orange); padding:14px; text-align:center; background:#0a0500; transition:all 0.3s;">
    <div style="color:var(--orange); font-size:1.6rem; font-family:'Orbitron',monospace; font-weight:700;">QUEUE</div>
    <div style="color:#555; font-size:0.7rem; margin-top:4px;">FIFO / LIFO ordering<br>LinkedList · ArrayDeque</div>
  </div>
</div>
</div>
""", unsafe_allow_html=True)

# ── COLLEGE SCENARIO ──────────────────────────────────────────────────────────
section_div("COLLEGE SCENARIO — REQUIREMENTS")
leak([
    '// CollegeManagementSystem — requirements analysis',
    '// Goal: store student names + marks + rankings + unique subjects + undo history',
])

st.markdown("""
<div style="display:grid; grid-template-columns:1fr 1fr; gap:16px; margin:14px 0;">

<div style="background:#050510; border:1px solid var(--dim); padding:18px;">
  <div style="color:var(--red); font-size:0.62rem; letter-spacing:4px; margin-bottom:12px;">REQUIREMENTS</div>
  <div style="color:#888; font-size:0.82rem; line-height:2.2;">
    <span style="color:var(--green)">①</span> Store student names <strong>in order of entry</strong><br>
    <span style="color:var(--green)">②</span> Avoid <strong>duplicate</strong> roll numbers / subjects<br>
    <span style="color:var(--green)">③</span> Map each student name to their <strong>marks</strong><br>
    <span style="color:var(--green)">④</span> <strong>Sort</strong> students by marks for ranking<br>
    <span style="color:var(--green)">⑤</span> <strong>Fast lookup</strong> by name — O(1)<br>
    <span style="color:var(--green)">⑥</span> <strong>Undo</strong> last grade change (LIFO)
  </div>
</div>

<div style="background:#050510; border:1px solid var(--dim); padding:18px;">
  <div style="color:var(--yellow); font-size:0.62rem; letter-spacing:4px; margin-bottom:12px;">COLLECTION CHOICES</div>
  <div style="font-size:0.8rem; line-height:2.4;">
    <span style="color:var(--green)">① ArrayList</span>   <span style="color:#555">→</span> <span style="color:#888">Ordered student names</span><br>
    <span style="color:#cc55ff)">② HashSet</span>    <span style="color:#555">→</span> <span style="color:#888">Unique roll numbers</span><br>
    <span style="color:var(--red)">③ HashMap</span>    <span style="color:#555">→</span> <span style="color:#888">Name → Marks mapping</span><br>
    <span style="color:var(--orange)">④ TreeMap</span>    <span style="color:#555">→</span> <span style="color:#888">Sorted marks ranking</span><br>
    <span style="color:var(--red)">⑤ HashMap</span>    <span style="color:#555">→</span> <span style="color:#888">Fast O(1) lookup</span><br>
    <span style="color:var(--blue)">⑥ Deque/Stack</span> <span style="color:#555">→</span> <span style="color:#888">Undo history</span>
  </div>
</div>

</div>
""", unsafe_allow_html=True)


# ── HIERARCHY TREE ────────────────────────────────────────────────────────────
section_div("JCF HIERARCHY")
leak(['// java.util — interface hierarchy (simplified)', '// Iterable → Collection → {List, Set, Queue} and Map is separate'])

st.markdown("""
<div class="viz-box">
<div class="viz-label">// JCF Class Hierarchy — hover nodes to explore</div>
<div class="tree-container">

  <div class="tree-level">
    <span class="tree-node interface">«interface» Iterable&lt;E&gt;</span>
    <span class="tree-node interface">«interface» Map&lt;K,V&gt;</span>
  </div>
  <div class="tree-connector">│&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│</div>
  <div class="tree-level">
    <span class="tree-node interface">«interface» Collection&lt;E&gt;</span>
    <span class="tree-node map-impl">«interface» SortedMap&lt;K,V&gt;</span>
  </div>
  <div class="tree-connector">┌──────────────┬──────────────┐&nbsp;&nbsp;&nbsp;│</div>
  <div class="tree-level">
    <span class="tree-node interface">«interface» List&lt;E&gt;</span>
    <span class="tree-node interface">«interface» Set&lt;E&gt;</span>
    <span class="tree-node interface">«interface» Queue&lt;E&gt;</span>
    <span class="tree-node interface">«interface» Deque&lt;E&gt;</span>
  </div>
  <div class="tree-connector">│&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│</div>
  <div class="tree-level">
    <span class="tree-node impl" title="Dynamic array">ArrayList</span>
    <span class="tree-node impl" title="Doubly-linked">LinkedList</span>
    <span class="tree-node impl" title="Hash table, no order">HashSet</span>
    <span class="tree-node impl" title="Red-Black Tree set">TreeSet</span>
    <span class="tree-node map-impl" title="Hash table map">HashMap</span>
    <span class="tree-node map-impl" title="Red-Black Tree map">TreeMap</span>
    <span class="tree-node abstract" title="Resizable array deque">ArrayDeque</span>
  </div>

</div>
<div style="margin-top:14px; display:flex; gap:20px; flex-wrap:wrap; font-size:0.68rem;">
  <span><span class="tree-node interface" style="padding:3px 8px;">«interface»</span> = abstract contract</span>
  <span><span class="tree-node impl" style="padding:3px 8px;">green</span> = List/Set impl</span>
  <span><span class="tree-node map-impl" style="padding:3px 8px;">red</span> = Map impl</span>
  <span><span class="tree-node abstract" style="padding:3px 8px;">blue</span> = Deque impl</span>
</div>
</div>
""", unsafe_allow_html=True)


# ── ARRAYLIST ─────────────────────────────────────────────────────────────────
section_div("01 — ARRAYLIST")
leak([
    "ArrayList<String> students = new ArrayList<>();  // initial capacity: 10",
    'students.add("Alice"); students.add("Bob"); students.add("Charlie");',
    'students.remove("Bob"); // O(n) — shifts all elements right of Bob left',
])

col1, col2 = st.columns([1, 1])
with col1:
    st.markdown("""
<div class="collection-card" style="border-left-color:var(--green);">
<div class="card-header">ArrayList <span class="card-type-badge" style="background:var(--green)">LIST</span></div>
<p style="color:#999; margin-top:12px; line-height:1.9; font-size:0.82rem;">
A <span style="color:var(--green)">resizable array</span> backed internally by a fixed-size array.
When capacity is exceeded it grows to <strong>1.5×</strong> its size (new array + System.arraycopy).
Perfect for storing ordered <em>student rosters</em> with fast index access.
</p>
<ul style="color:#666; font-size:0.78rem; margin-top:12px; line-height:2.2;">
<li><span style="color:var(--green)">get(i)</span> → <strong>O(1)</strong> — direct array index</li>
<li><span style="color:var(--yellow)">add(e)</span> → <strong>O(1)</strong> amortised — end append</li>
<li><span style="color:var(--red)">remove(i)</span> → <strong>O(n)</strong> — element shifting</li>
<li><span style="color:var(--blue)">contains(e)</span> → <strong>O(n)</strong> — linear scan</li>
<li><span style="color:#aaa">Maintains insertion order ✓</span></li>
<li><span style="color:#aaa">Allows duplicate entries ✓</span></li>
<li><span style="color:#aaa">Not thread-safe (use Collections.synchronizedList)</span></li>
</ul>
</div>
""", unsafe_allow_html=True)

with col2:
    st.markdown("""
<div class="viz-box">
<div class="viz-label">// MEMORY LAYOUT — student roster array</div>
<div style="color:#444; font-size:0.68rem; margin-bottom:10px;">Internal array[] with indices:</div>
<div class="arr-row">
  <div class="arr-slot highlight"><span class="idx">idx 0</span>Alice</div>
  <div class="arr-slot"><span class="idx">idx 1</span>Bob</div>
  <div class="arr-slot"><span class="idx">idx 2</span>Charlie</div>
  <div class="arr-slot"><span class="idx">idx 3</span>Diana</div>
  <div class="arr-slot"><span class="idx">idx 4</span>Eve</div>
  <div class="arr-slot" style="color:#222;border-color:#222;"><span class="idx">idx 5</span>null</div>
  <div class="arr-slot" style="color:#222;border-color:#222;"><span class="idx">idx 6</span>null</div>
</div>
<div style="margin-top:10px; color:#444; font-size:0.7rem;">
  ↑ get(0) → "Alice" in O(1) (direct array access)<br>
  Capacity: 10 → grows to 15 → 22 → 33 → …
</div>
<div style="margin-top:12px; color:var(--red); font-size:0.68rem;">After remove("Bob") — shift left O(n):</div>
<div class="arr-row" style="margin-top:6px;">
  <div class="arr-slot"><span class="idx">idx 0</span>Alice</div>
  <div class="arr-slot"><span class="idx">idx 1</span>Charlie</div>
  <div class="arr-slot"><span class="idx">idx 2</span>Diana</div>
  <div class="arr-slot"><span class="idx">idx 3</span>Eve</div>
  <div class="arr-slot" style="color:#1a1a1a;border-color:#1a1a1a;"><span class="idx">idx 4</span>null</div>
</div>
</div>
""", unsafe_allow_html=True)

with st.expander("📄 VIEW JAVA CODE — ArrayList"):
    java_code_block(ARRAYLIST_CODE)

# ── LIVE ARRAYLIST DEMO ──────────────────────────────────────────────────────
st.markdown('<div class="interactive-box">', unsafe_allow_html=True)
st.markdown('<div style="color:var(--blue); font-size:0.65rem; letter-spacing:5px; margin-bottom:12px;">▶ LIVE DEMO — ARRAYLIST OPERATIONS</div>', unsafe_allow_html=True)

c1, c2, c3 = st.columns([2, 1, 1])
with c1:
    new_name = st.text_input("Student name:", placeholder="e.g. Frank", key="al_input", label_visibility="collapsed")
with c2:
    add_btn = st.button("➕ ADD", key="al_add")
with c3:
    del_btn = st.button("➖ REMOVE LAST", key="al_del")

if add_btn and new_name.strip():
    if new_name.strip() not in st.session_state.arraylist_items:
        st.session_state.arraylist_items.append(new_name.strip())
    else:
        st.warning(f"'{new_name.strip()}' already in roster!")

if del_btn and st.session_state.arraylist_items:
    removed = st.session_state.arraylist_items.pop()
    st.info(f"Removed: {removed}")

slots_html = ""
for i, name in enumerate(st.session_state.arraylist_items):
    cls = "highlight" if i == 0 else ""
    slots_html += f'<div class="arr-slot {cls}"><span class="idx">idx {i}</span>{name}</div>'

st.markdown(f"""
<div style="margin-top:10px;">
  <div style="color:#444; font-size:0.68rem; margin-bottom:8px;">Current ArrayList [{len(st.session_state.arraylist_items)} elements]:</div>
  <div class="arr-row">{slots_html}</div>
  <div style="color:#333; font-size:0.68rem; margin-top:8px;">size={len(st.session_state.arraylist_items)} · capacity auto-managed · idx 0 highlighted</div>
</div>
""", unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)


# ── LINKEDLIST ────────────────────────────────────────────────────────────────
section_div("02 — LINKEDLIST")
leak([
    "LinkedList<String> queue = new LinkedList<>();  // implements Deque",
    'queue.addLast("Alice"); queue.addFirst("VIP");  // O(1) both ends',
    'queue.pollFirst();  // removes and returns HEAD node — O(1)',
])

col1, col2 = st.columns([1, 1])
with col1:
    st.markdown("""
<div class="collection-card" style="border-left-color:var(--blue);">
<div class="card-header" style="color:var(--blue);">LinkedList <span class="card-type-badge" style="background:var(--blue)">LIST+DEQUE</span></div>
<p style="color:#999; margin-top:12px; line-height:1.9; font-size:0.82rem;">
Each element is a <span style="color:var(--blue)">Node</span> object containing
<code>data</code>, a <code>next</code> pointer, and a <code>prev</code> pointer.
There's no index — traversal requires pointer chasing.
Great for <em>exam entry queues</em> with constant-time head/tail ops.
</p>
<ul style="color:#666; font-size:0.78rem; margin-top:12px; line-height:2.2;">
<li><span style="color:var(--green)">addFirst/addLast</span> → <strong>O(1)</strong></li>
<li><span style="color:var(--green)">removeFirst/removeLast</span> → <strong>O(1)</strong></li>
<li><span style="color:var(--red)">get(index)</span> → <strong>O(n)</strong> — must traverse chain</li>
<li><span style="color:var(--yellow)">More memory</span> than ArrayList (node overhead)</li>
<li><span style="color:#aaa">Implements both List AND Deque ✓</span></li>
<li><span style="color:#aaa">Use when frequent head/tail insert/remove</span></li>
</ul>
</div>
""", unsafe_allow_html=True)

with col2:
    st.markdown("""
<div class="viz-box">
<div class="viz-label">// NODE CHAIN — exam entry queue</div>
<div class="ll-row">
  <div class="ll-node head">VIP_Student<br><span style="font-size:0.55rem;color:#666;">HEAD</span></div>
  <div class="ll-arrow">⟶</div>
  <div class="ll-node">Alice</div>
  <div class="ll-arrow">⟶</div>
  <div class="ll-node">Bob</div>
  <div class="ll-arrow">⟶</div>
  <div class="ll-node">Charlie<br><span style="font-size:0.55rem;color:#666;">TAIL</span></div>
  <div class="ll-arrow">⟶</div>
  <div class="ll-null">null</div>
</div>
<div style="margin-top:14px; color:#444; font-size:0.7rem; line-height:1.8;">
  Each node: [ prev_ptr | data | next_ptr ]<br>
  pollFirst() → HEAD=VIP removed, HEAD becomes Alice
</div>
<div style="margin-top:12px;">
  <div style="color:var(--blue); font-size:0.68rem; margin-bottom:6px;">Node&lt;E&gt; structure:</div>
  <div style="display:flex; gap:0; align-items:stretch;">
    <div style="border:1px solid var(--blue); padding:6px 10px; color:var(--blue); font-size:0.7rem; background:#00001a;">← prev</div>
    <div style="border:1px solid var(--yellow); padding:6px 12px; color:var(--yellow); font-size:0.7rem; background:#1a1400;">data</div>
    <div style="border:1px solid var(--blue); padding:6px 10px; color:var(--blue); font-size:0.7rem; background:#00001a;">next →</div>
  </div>
</div>
</div>
""", unsafe_allow_html=True)

with st.expander("📄 VIEW JAVA CODE — LinkedList"):
    java_code_block(LINKEDLIST_CODE)

info("LinkedList vs ArrayList: Use <strong>ArrayList</strong> when you mostly <em>read by index</em>. Use <strong>LinkedList</strong> when you frequently <em>insert/remove at both ends</em>. LinkedList has higher per-element memory overhead due to Node objects.")


# ── HASHMAP ───────────────────────────────────────────────────────────────────
section_div("03 — HASHMAP")
leak([
    'HashMap<String, Integer> marks = new HashMap<>();  // 16 buckets, load=0.75',
    'marks.put("Alice", 92);  // hash("Alice") → bucket_index → store',
    'marks.get("Alice");      // hash("Alice") → bucket_index → 92   O(1) avg',
])

col1, col2 = st.columns([1, 1])
with col1:
    st.markdown("""
<div class="collection-card" style="border-left-color:var(--red);">
<div class="card-header" style="color:var(--red);">HashMap <span class="card-type-badge" style="background:var(--red)">MAP</span></div>
<p style="color:#999; margin-top:12px; line-height:1.9; font-size:0.82rem;">
Stores <span style="color:var(--red)">key→value pairs</span> in an array of <em>buckets</em>.
The key's <code>hashCode()</code> determines the bucket index. At load factor 0.75,
the internal array doubles in size (<em>rehashing</em>). Ideal for student name→marks lookups.
</p>
<ul style="color:#666; font-size:0.78rem; margin-top:12px; line-height:2.2;">
<li><span style="color:var(--green)">put/get/remove</span> → <strong>O(1)</strong> average</li>
<li><span style="color:var(--yellow)">Keys must be unique</span> (overwrite on duplicate)</li>
<li><span style="color:var(--red)">No ordering guaranteed</span></li>
<li><span style="color:#aaa">One null key allowed</span></li>
<li><span style="color:#aaa">Not thread-safe (use ConcurrentHashMap)</span></li>
<li><span style="color:#aaa">getOrDefault() avoids NullPointerException</span></li>
</ul>
</div>
""", unsafe_allow_html=True)

with col2:
    st.markdown("""
<div class="viz-box">
<div class="viz-label">// HASH TABLE — marks lookup</div>
<div style="color:#333; font-size:0.68rem; margin-bottom:10px;">hash(name) → bucket → value:</div>
""" + "".join([
    f'<div class="map-row"><div class="map-key">{k}</div><div class="map-arrow">→</div><div class="map-val">{v}</div></div>'
    for k, v in st.session_state.hashmap_data.items()
]) + """
<div style="margin-top:12px; color:#333; font-size:0.68rem; line-height:1.8;">
  Internals: Entry[] array of linked lists (buckets)<br>
  Load factor 0.75 → rehash at 75% capacity<br>
  Java 8+: bucket becomes TreeMap at 8 entries (treeify)
</div>
</div>
""", unsafe_allow_html=True)

with st.expander("📄 VIEW JAVA CODE — HashMap"):
    java_code_block(HASHMAP_CODE)

# ── LIVE HASHMAP DEMO ─────────────────────────────────────────────────────────
st.markdown('<div class="interactive-box">', unsafe_allow_html=True)
st.markdown('<div style="color:var(--blue); font-size:0.65rem; letter-spacing:5px; margin-bottom:12px;">▶ LIVE DEMO — HASHMAP LOOKUP</div>', unsafe_allow_html=True)

hm_col1, hm_col2, hm_col3 = st.columns([2, 1, 1])
with hm_col1:
    lookup_name = st.selectbox("Look up student:", options=list(st.session_state.hashmap_data.keys()), key="hm_select", label_visibility="collapsed")
with hm_col2:
    update_score = st.text_input("New score:", placeholder="0-100", key="hm_score", label_visibility="collapsed")
with hm_col3:
    update_btn = st.button("✏ UPDATE", key="hm_update")

if update_btn and update_score.strip().isdigit():
    st.session_state.hashmap_data[lookup_name] = int(update_score.strip())
    st.success(f"Updated {lookup_name} → {update_score}")

if lookup_name in st.session_state.hashmap_data:
    score = st.session_state.hashmap_data[lookup_name]
    grade = "A+" if score >= 90 else "A" if score >= 80 else "B" if score >= 70 else "C"
    st.markdown(f"""
<div style="background:#050510; border:1px solid var(--green); padding:14px; margin-top:10px; font-size:0.82rem; color:var(--green);">
  marks.get(<span style="color:var(--orange)">"{lookup_name}"</span>) → <span style="color:var(--yellow); font-size:1.2rem; font-family:'Orbitron',monospace;">{score}</span>
  &nbsp;&nbsp;|&nbsp;&nbsp; Grade: <span style="color:var(--cyan);">{grade}</span>
  &nbsp;&nbsp;|&nbsp;&nbsp; O(1) lookup ✓
</div>
""", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)


# ── TREEMAP ───────────────────────────────────────────────────────────────────
section_div("04 — TREEMAP")
leak([
    'TreeMap<Integer, String> lb = new TreeMap<>(Collections.reverseOrder());',
    '// Backed by Red-Black Tree — self-balancing BST — always sorted by key',
    'lb.firstKey(); lb.lastKey(); lb.headMap(90); // O(log n) range queries',
])

col1, col2 = st.columns([1, 1])
with col1:
    st.markdown("""
<div class="collection-card" style="border-left-color:var(--orange);">
<div class="card-header" style="color:var(--orange);">TreeMap <span class="card-type-badge" style="background:var(--orange)">SORTED MAP</span></div>
<p style="color:#999; margin-top:12px; line-height:1.9; font-size:0.82rem;">
Backed by a <span style="color:var(--orange)">Red-Black Tree</span> — a self-balancing Binary Search Tree.
Every key is always sorted. Height stays O(log n). Perfect for
<em>leaderboards</em> and <em>range queries</em> (top 3 students, students above 80, etc.).
</p>
<ul style="color:#666; font-size:0.78rem; margin-top:12px; line-height:2.2;">
<li><span style="color:var(--yellow)">put/get/remove</span> → <strong>O(log n)</strong></li>
<li><span style="color:var(--green)">Always sorted by key</span> — no extra step</li>
<li><span style="color:var(--green)">firstKey()/lastKey()</span> → <strong>O(log n)</strong></li>
<li><span style="color:var(--green)">headMap/tailMap/subMap</span> → range queries</li>
<li><span style="color:var(--red)">No null keys</span> (NPE thrown)</li>
<li><span style="color:#aaa">Slower than HashMap — use when ordering needed</span></li>
</ul>
</div>
""", unsafe_allow_html=True)

with col2:
    sorted_marks = sorted(st.session_state.hashmap_data.items(), key=lambda x: x[1], reverse=True)
    map_rows = ""
    for i, (name, score) in enumerate(sorted_marks):
        rank_class = "rank1" if i == 0 else ""
        medal = " 🥇" if i == 0 else " 🥈" if i == 1 else " 🥉" if i == 2 else ""
        map_rows += f'<div class="map-row"><div class="map-key" style="{"border-color:var(--yellow);color:var(--yellow);" if i==0 else ""}">{score}</div><div class="map-arrow">→</div><div class="map-val {rank_class}">{name}  ← RANK {i+1}{medal}</div></div>'

    st.markdown(f"""
<div class="viz-box">
<div class="viz-label">// RED-BLACK TREE leaderboard (reverseOrder)</div>
<div style="color:#333; font-size:0.68rem; margin-bottom:10px;">TreeMap&lt;marks, name&gt; — auto sorted desc:</div>
{map_rows}
<div style="margin-top:12px; color:#333; font-size:0.68rem; line-height:1.8;">
  Red-Black Tree: every path root→leaf has same black-node count<br>
  Self-balancing → height always O(log n) → guaranteed ops<br>
  <span style="color:var(--orange)">firstKey()</span> = {sorted_marks[0][1]} &nbsp;|&nbsp; <span style="color:var(--orange)">lastKey()</span> = {sorted_marks[-1][1]}
</div>
</div>
""", unsafe_allow_html=True)

with st.expander("📄 VIEW JAVA CODE — TreeMap"):
    java_code_block(TREEMAP_CODE)

warn("TreeMap keys must implement <code>Comparable</code> OR you must pass a custom <code>Comparator</code> to the constructor. Null keys throw NullPointerException at runtime.")


# ── HASHSET ───────────────────────────────────────────────────────────────────
section_div("05 — HASHSET")
leak([
    'HashSet<String> enrolled = new HashSet<>();',
    'enrolled.add("Math"); enrolled.add("Math"); // returns false — already present',
    'enrolled.size(); // → 1 not 2 — HashMap<E,PRESENT> internally',
])

col1, col2 = st.columns([1, 1])
with col1:
    st.markdown("""
<div class="collection-card" style="border-left-color:#aa00ff;">
<div class="card-header" style="color:#cc55ff;">HashSet <span class="card-type-badge" style="background:#aa00ff">SET</span></div>
<p style="color:#999; margin-top:12px; line-height:1.9; font-size:0.82rem;">
Backed internally by a <span style="color:#cc55ff">HashMap&lt;E, PRESENT&gt;</span>
where PRESENT is a static dummy Object. Guarantees <strong>uniqueness</strong>.
Perfect for tracking enrolled subject IDs — no accidental duplicates.
</p>
<ul style="color:#666; font-size:0.78rem; margin-top:12px; line-height:2.2;">
<li><span style="color:var(--green)">add/contains/remove</span> → <strong>O(1)</strong> average</li>
<li><span style="color:var(--yellow)">Duplicates silently ignored</span> (returns false)</li>
<li><span style="color:var(--red)">No order guarantee</span></li>
<li><span style="color:#aaa">One null element allowed</span></li>
<li><span style="color:#aaa">Set operations: addAll (union), retainAll (intersect)</span></li>
</ul>
</div>
""", unsafe_allow_html=True)

with col2:
    st.markdown("""
<div class="viz-box">
<div class="viz-label">// UNIQUE SUBJECT ENROLLMENT</div>
<div style="color:#333; font-size:0.68rem; margin-bottom:8px;">
  Input: ["Math", "Physics", "CS", "Math"] ← duplicate!
</div>
<div class="set-row">
  <div class="set-item">Math</div>
  <div class="set-item">Physics</div>
  <div class="set-item">CS</div>
  <div class="set-item dup-strike">Math ✗</div>
</div>
<div style="margin-top:10px; color:var(--red); font-size:0.68rem;">
  ↑ Second "Math": add() → map.put(Math, PRESENT) → key exists → returns false
</div>
<div style="margin-top:12px; color:#333; font-size:0.68rem; line-height:1.8;">
  Internal: HashMap&lt;E, Object&gt; where Object = static PRESENT<br>
  contains(x) → map.containsKey(x) — O(1) hash lookup<br>
  Set after add: {Math, Physics, CS}  size=3
</div>
</div>
""", unsafe_allow_html=True)

with st.expander("📄 VIEW JAVA CODE — HashSet"):
    java_code_block(HASHSET_CODE)


# ── STACK / DEQUE ─────────────────────────────────────────────────────────────
section_div("06 — STACK / DEQUE (LIFO)")
leak([
    '// Modern: Deque<String> history = new ArrayDeque<>(); (preferred over Stack)',
    'history.push("Alice: 80→85");  // pushes to FRONT',
    'history.pop();  // LIFO — removes from FRONT — O(1)',
])

col1, col2 = st.columns([1, 1])
with col1:
    st.markdown("""
<div class="collection-card" style="border-left-color:var(--cyan);">
<div class="card-header" style="color:var(--cyan);">Stack / Deque <span class="card-type-badge" style="background:var(--cyan);color:#000">LIFO</span></div>
<p style="color:#999; margin-top:12px; line-height:1.9; font-size:0.82rem;">
<span style="color:var(--cyan)">Last In, First Out.</span> The legacy <code>Stack</code> class extends Vector
(synchronized, slow). The modern recommended approach is to use
<code>Deque&lt;E&gt; stack = new ArrayDeque&lt;&gt;();</code>
Ideal for <em>undo history</em> of grade edits.
</p>
<ul style="color:#666; font-size:0.78rem; margin-top:12px; line-height:2.2;">
<li><span style="color:var(--green)">push/pop/peek</span> → <strong>O(1)</strong></li>
<li><span style="color:var(--yellow)">LIFO</span> — last pushed, first popped</li>
<li><span style="color:var(--red)">EmptyStackException</span> if pop on empty</li>
<li><span style="color:var(--blue)">Prefer ArrayDeque</span> over legacy Stack class</li>
<li><span style="color:#aaa">ArrayDeque is faster — no synchronization overhead</span></li>
</ul>
</div>
""", unsafe_allow_html=True)

with col2:
    stack_slots = ""
    items_display = list(reversed(st.session_state.stack_items))
    for i, item in enumerate(items_display):
        cls = "top" if i == 0 else ""
        label = " ← TOP (pop next)" if i == 0 else ""
        stack_slots += f'<div class="stack-item {cls}">{item}{label}</div>'

    st.markdown(f"""
<div class="viz-box">
<div class="viz-label">// LIVE UNDO STACK — grade edit history</div>
<div style="color:#333; font-size:0.68rem; margin-bottom:10px;">Stack grows upward. TOP = most recent edit:</div>
<div class="stack-col">
{stack_slots if stack_slots else '<div style="color:#333; font-size:0.8rem; padding:20px; text-align:center;">EMPTY STACK</div>'}
</div>
<div style="margin-top:12px; color:#333; font-size:0.68rem; line-height:1.8;">
  push() → add to top &nbsp;|&nbsp; pop() → remove from top<br>
  peek() → view top without removing &nbsp;|&nbsp; size: {len(st.session_state.stack_items)}
</div>
</div>
""", unsafe_allow_html=True)

with st.expander("📄 VIEW JAVA CODE — Stack / Deque"):
    java_code_block(STACK_CODE)

# ── LIVE STACK DEMO ───────────────────────────────────────────────────────────
st.markdown('<div class="interactive-box">', unsafe_allow_html=True)
st.markdown('<div style="color:var(--blue); font-size:0.65rem; letter-spacing:5px; margin-bottom:12px;">▶ LIVE DEMO — STACK PUSH/POP</div>', unsafe_allow_html=True)

s1, s2, s3 = st.columns([2, 1, 1])
with s1:
    push_val = st.text_input("Grade edit to push:", placeholder='e.g. "Eve: 85→90"', key="stack_push", label_visibility="collapsed")
with s2:
    push_btn = st.button("⬆ PUSH", key="stack_push_btn")
with s3:
    pop_btn = st.button("⬇ POP (UNDO)", key="stack_pop_btn")

if push_btn and push_val.strip():
    st.session_state.stack_items.append(push_val.strip())
    st.success(f"Pushed: {push_val.strip()}")

if pop_btn:
    if st.session_state.stack_items:
        popped = st.session_state.stack_items.pop()
        st.info(f"Undone (popped): {popped}")
    else:
        st.error("EmptyStackException! Nothing to undo.")

st.markdown('</div>', unsafe_allow_html=True)


# ── ITERATOR PATTERN ─────────────────────────────────────────────────────────
section_div("BONUS — ITERATOR & COLLECTIONS UTIL")

tab1, tab2 = st.tabs(["  ITERATOR PATTERN  ", "  COLLECTIONS UTILITY  "])
with tab1:
    st.markdown("""
<div class="collection-card" style="border-left-color:var(--cyan);">
<div class="card-header" style="color:var(--cyan);">Iterator Pattern <span class="card-type-badge" style="background:var(--cyan);color:#000">DESIGN</span></div>
<p style="color:#999; margin-top:12px; line-height:1.9; font-size:0.82rem;">
The <span style="color:var(--cyan)">Iterator</span> interface provides a standard way to traverse any Collection
without exposing its internal structure. Every Collection implements <code>Iterable&lt;E&gt;</code>,
which provides <code>iterator()</code>. The enhanced for-loop uses this implicitly.
Key method: <code>it.remove()</code> — the ONLY safe way to remove during iteration.
</p>
<ul style="color:#666; font-size:0.78rem; margin-top:12px; line-height:2.2;">
<li><span style="color:var(--green)">hasNext()</span> — returns true if more elements remain</li>
<li><span style="color:var(--yellow)">next()</span> — advances cursor and returns element</li>
<li><span style="color:var(--red)">remove()</span> — safely removes the last next()-returned element</li>
<li><span style="color:#aaa">ConcurrentModificationException if you modify list without Iterator</span></li>
</ul>
</div>
""", unsafe_allow_html=True)
    with st.expander("📄 VIEW JAVA CODE — Iterator"):
        java_code_block(ITERATOR_CODE)

with tab2:
    st.markdown("""
<div class="collection-card" style="border-left-color:var(--orange);">
<div class="card-header" style="color:var(--orange);">Collections Utility <span class="card-type-badge" style="background:var(--orange)">ALGORITHMS</span></div>
<p style="color:#999; margin-top:12px; line-height:1.9; font-size:0.82rem;">
<code>java.util.Collections</code> is a final utility class with <strong>static methods</strong>
that operate on Collection objects. It provides built-in algorithms — sorting,
searching, shuffling, min/max, frequency — so you never need to implement them yourself.
</p>
<ul style="color:#666; font-size:0.78rem; margin-top:12px; line-height:2.2;">
<li><span style="color:var(--green)">sort(list)</span> — TimSort, stable O(n log n)</li>
<li><span style="color:var(--green)">binarySearch(list, key)</span> — O(log n), list must be sorted</li>
<li><span style="color:var(--yellow)">shuffle(list)</span> — random permutation O(n)</li>
<li><span style="color:var(--yellow)">reverse(list)</span> — in-place reversal O(n)</li>
<li><span style="color:var(--blue)">min(collection) / max(collection)</span> — O(n)</li>
<li><span style="color:#aaa">unmodifiableList/Set/Map — create read-only wrappers</span></li>
</ul>
</div>
""", unsafe_allow_html=True)
    with st.expander("📄 VIEW JAVA CODE — Collections Utility"):
        java_code_block(COLLECTIONS_UTIL_CODE)


# ── COMPARISON TABLE ──────────────────────────────────────────────────────────
section_div("COMPARISON TABLE")
leak([
    "// Quick reference — pick the RIGHT collection for the RIGHT job",
    "// Rule: right structure = better performance + cleaner code",
])

st.markdown("""
<table class="comp-table">
<thead>
  <tr>
    <th>Collection</th>
    <th>Interface</th>
    <th>Ordered?</th>
    <th>Duplicates?</th>
    <th>Key→Val?</th>
    <th>get()</th>
    <th>add()</th>
    <th>Best College Use</th>
  </tr>
</thead>
<tbody>
  <tr class="row-highlight">
    <td>ArrayList</td><td>List</td>
    <td class="yes">✓ insertion</td><td class="yes">✓</td><td class="no">✗</td>
    <td>O(1)</td><td>O(1)*</td><td>Student roster, index access</td>
  </tr>
  <tr>
    <td>LinkedList</td><td>List, Deque</td>
    <td class="yes">✓ insertion</td><td class="yes">✓</td><td class="no">✗</td>
    <td>O(n)</td><td>O(1)</td><td>Exam queue, frequent head ops</td>
  </tr>
  <tr class="row-highlight">
    <td>HashMap</td><td>Map</td>
    <td class="no">✗</td><td>Keys:✗ Val:✓</td><td class="yes">✓</td>
    <td>O(1)*</td><td>O(1)*</td><td>Name → Marks lookup</td>
  </tr>
  <tr>
    <td>TreeMap</td><td>SortedMap</td>
    <td class="yes">✓ sorted key</td><td>Keys:✗ Val:✓</td><td class="yes">✓</td>
    <td>O(log n)</td><td>O(log n)</td><td>Leaderboard, ranked results</td>
  </tr>
  <tr class="row-highlight">
    <td>HashSet</td><td>Set</td>
    <td class="no">✗</td><td class="no">✗</td><td class="no">✗</td>
    <td>O(1)*</td><td>O(1)*</td><td>Unique subject IDs</td>
  </tr>
  <tr>
    <td>ArrayDeque</td><td>Deque</td>
    <td class="yes">✓ LIFO/FIFO</td><td class="yes">✓</td><td class="no">✗</td>
    <td>O(n)</td><td>O(1)</td><td>Undo history, task queue</td>
  </tr>
</tbody>
</table>
<div style="color:#333; font-size:0.65rem; margin-top:8px; letter-spacing:2px;">* average case — worst case O(n) due to hash collisions</div>
""", unsafe_allow_html=True)


# ── QUIZ ──────────────────────────────────────────────────────────────────────
section_div("KNOWLEDGE CHECK — QUIZ")
leak([
    '// Test your understanding — 5 questions on Java Collections',
    '// Score tracked in session — can you get 5/5?',
])

score_col, _, reset_col = st.columns([2, 3, 1])
with score_col:
    total_answered = len(st.session_state.quiz_answered)
    st.markdown(f"""
<div class="score-display">
  <div style="color:#555; font-size:0.6rem; letter-spacing:4px; margin-bottom:4px;">SCORE</div>
  <div style="font-size:1.8rem; color:var(--yellow);">{st.session_state.quiz_score} / {total_answered}</div>
  <div style="color:#333; font-size:0.65rem; letter-spacing:2px; margin-top:4px;">{total_answered}/5 answered</div>
</div>
""", unsafe_allow_html=True)

with reset_col:
    if st.button("🔄 RESET", key="quiz_reset"):
        st.session_state.quiz_score = 0
        st.session_state.quiz_answered = {}
        st.rerun()

st.markdown("<br>", unsafe_allow_html=True)

for i, q_data in enumerate(QUIZ):
    qid = f"q{i}"
    with st.expander(f"{'✅' if qid in st.session_state.quiz_answered and st.session_state.quiz_answered[qid]['correct'] else '❌' if qid in st.session_state.quiz_answered else '❓'}  {q_data['q']}"):
        if qid not in st.session_state.quiz_answered:
            choice = st.radio("Select answer:", q_data["options"], key=f"radio_{qid}", label_visibility="collapsed", index=None)
            if st.button(f"SUBMIT", key=f"submit_{qid}"):
                if choice:
                    correct = (choice == q_data["answer"])
                    st.session_state.quiz_answered[qid] = {"choice": choice, "correct": correct}
                    if correct:
                        st.session_state.quiz_score += 1
                    st.rerun()
                else:
                    st.warning("Select an answer first!")
        else:
            result = st.session_state.quiz_answered[qid]
            if result["correct"]:
                st.success(f"✅ CORRECT! → {result['choice']}")
            else:
                st.error(f"❌ Wrong. You chose: {result['choice']}  |  Correct: {q_data['answer']}")
            st.markdown(f'<div class="info-panel">💡 {q_data["explain"]}</div>', unsafe_allow_html=True)

if len(st.session_state.quiz_answered) == 5:
    final = st.session_state.quiz_score
    if final == 5:
        st.success("🏆 PERFECT SCORE! You've mastered Java Collections!")
    elif final >= 3:
        st.info(f"👍 {final}/5 — Good work! Review the sections you missed.")
    else:
        st.warning(f"📚 {final}/5 — Keep studying! Use the sections above for reference.")


# ── FULL DEMO ─────────────────────────────────────────────────────────────────
section_div("COLLEGE SCENARIO — LIVE EXECUTION")
leak([
    "// CollegeManagementSystem.java — ALL 5 collections combined",
    "// WARNING: classified source code exposure in sector 7 — edu-mode ON",
    'ArrayList + HashMap + TreeMap + HashSet + ArrayDeque — all operational',
])

st.markdown("""
<div class="collection-card" style="border-left-color:var(--yellow);">
<div class="card-header" style="color:var(--yellow);">
  COLLEGE MANAGEMENT SYSTEM
  <span class="card-type-badge" style="background:var(--yellow);color:#000">EXECUTE</span>
</div>
<p style="color:#999; font-size:0.82rem; margin-top:12px; line-height:1.9;">
This simulates a <span style="color:var(--yellow)">complete Java execution</span> using all 5 collection types.
Watch the terminal output appear line-by-line, exactly as a JVM would print it.
</p>
</div>
""", unsafe_allow_html=True)

with st.expander("📄 FULL SOURCE — CollegeManagementSystem.java", expanded=True):
    java_code_block(DEMO_FULL_CODE)

st.markdown("<br>", unsafe_allow_html=True)
c1, c2 = st.columns([1, 2])
with c1:
    run_clicked = st.button("▶  RUN PROGRAM", type="primary", use_container_width=True)
with c2:
    st.markdown("""
<div style="color:#333; font-size:0.72rem; padding-top:8px; line-height:2; letter-spacing:1px;">
  Simulates: <span style="color:#555">javac + java</span> execution<br>
  Uses: ArrayList · HashMap · TreeMap · HashSet · ArrayDeque
</div>
""", unsafe_allow_html=True)

if run_clicked:
    run_demo()


# ── FOOTER ────────────────────────────────────────────────────────────────────
section_div("END OF TRANSMISSION")
leak([
    "} // end class CollegeManagementSystem",
    "// java.util — Collection Framework since JDK 1.2 — current: JDK 21+",
    '// "Right collection for the right task makes programs efficient and easy to manage."',
])

st.markdown("""
<div class="footer-box">
  JAVA COLLECTION FRAMEWORK // EDUCATIONAL DEMO // SACHIN KUMAWAT × KARMANYA JAKHOTIA<br>
  <span style="color:#1a1a2e; margin-top:6px; display:block;">
    ArrayList · LinkedList · HashMap · TreeMap · HashSet · ArrayDeque · Iterator · Collections
  </span>
  <span style="color:#111; margin-top:4px; display:block;">☕ FOP (JAVA) // BUILT WITH STREAMLIT</span>
</div>
""", unsafe_allow_html=True)
