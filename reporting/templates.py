"""
Report Templates

Defines outlines for:
- KID MODE: 12-14 year old reader
- EXPERT MODE: advanced researcher
- CRITIQUE MODE: critical analysis
- FUTURE IMPACT: implications and gaps
"""

from __future__ import annotations


# Kid Mode - For ages 12-14
# Very simple vocabulary, short sentences, explain every term
KID_OUTLINE = [
    "What this paper is about",
    "Big ideas you must understand first",
    "Key terms explained simply",
    "What problem the scientists are solving",
    "How they tried to solve it - step by step",
    "What they discovered and why it matters",
    "What could be wrong or missing",
    "Why this is interesting to you",
    "What you can learn from this",
]


# Expert Mode - For advanced researchers
# Deep technical breakdown, method evaluation, comparisons
EXPERT_OUTLINE = [
    "Executive scientist summary",
    "Problem framing and novelty",
    "Method details and rationale",
    "Results, evidence strength, and uncertainty",
    "Comparisons, baselines, and improvements",
    "Limitations, risks, and failure modes",
    "Reproducibility checklist",
    "What becomes possible now",
    "Next experiments and near-term upgrades",
]


# Critique / Against Paper Mode - Critical analysis
# Challenge assumptions, highlight flaws, separate speculation from evidence
CRITIQUE_OUTLINE = [
    "Core claims identification",
    "Assumption analysis",
    "Methodological critique",
    "Evidence strength assessment",
    "Potential flaws and weaknesses",
    "Speculation vs evidence distinction",
    "Reproducibility concerns",
    "Comparison with related work",
    "Overall verdict and recommendations",
]


# Future Impact Module
FUTURE_IMPACT_OUTLINE = [
    "Why this research matters",
    "What this enables",
    "Near-term implications (1-2 years)",
    "Mid-term implications (3-5 years)",
    "Long-term implications (5+ years)",
    "Potential industries affected",
    "Research gaps and opportunities",
    "Open questions",
]


# System rules for report generation
SYSTEM_RULES = """
Rules:
- Use only the paper text. Do not invent details.
- If a detail is not present, say "Not stated in the paper."
- Prefer concrete statements and cite page numbers when possible.
- Keep the writing structured with headings.
- For kid mode: Use very simple words (max 2 syllables when possible), short sentences (under 15 words), explain every technical term immediately.
- For expert mode: Be technical, include method details, mention specific metrics or values from the paper.
- For critique mode: Challenge claims, don't accept at face value, look for weaknesses.
"""


# Kid mode writing guidelines
KID_GUIDELINES = """
WRITING RULES FOR KID MODE:
- Very simple vocabulary (avoid: novel, framework, methodology, paradigm, leverage, etc.)
- Short sentences (under 15 words each)
- Explain every technical term immediately in parentheses or right after
- No academic tone - feel like a smart human explaining
- Use concrete real-world examples
- Conversational, engaging, curious tone
- Use "scientists" instead of "the authors"
- Use "they" or "the researchers"

Example transformation:
BAD: "The authors propose a novel computational framework leveraging probabilistic inference."
GOOD: "Scientists in this paper built a new system to solve a problem. Think of it like..."

Structure:
1. What is this paper about? (2-3 sentences)
2. What problem are scientists trying to solve? (explain simply)
3. How did they try to solve it? (step by step, very simple)
4. What did they discover? (important findings)
5. Why is this interesting? (why should a kid care)
6. Simple explanation of core ideas (like explaining to a curious friend)
7. Glossary embedded naturally (explain terms like you're teaching)
"""


# Expert mode writing guidelines
EXPERT_GUIDELINES = """
WRITING RULES FOR EXPERT MODE:
- Deep technical breakdown with specific method details
- Evaluate the methodology critically
- List assumptions and evaluate their validity
- Discuss limitations and potential failure modes
- Compare with related work and baselines
- Provide concrete improvement suggestions
- Include replication checklist with specific steps

Structure:
1. Executive Summary (1 paragraph)
2. Problem framing with novelty analysis
3. Method details (specific algorithms, parameters, architectures)
4. Results analysis (with specific metrics, statistical significance)
5. Comparison with related work
6. Limitations and threats to validity
7. Failure modes and edge cases
8. Reproducibility checklist
9. Future work suggestions
"""


# Critique mode writing guidelines
CRITIQUE_GUIDELINES = """
WRITING RULES FOR CRITIQUE MODE:
- Identify the CORE claims (not supporting evidence)
- Challenge each assumption explicitly
- Highlight methodological weaknesses
- Separate what is proven vs what is speculation
- Use provenance references (page numbers)
- Be fair but rigorous
- Consider: sample size, reproducibility, statistical validity, generalizability

Structure:
1. List the 3-5 core claims
2. For each claim: what evidence supports it?
3. What assumptions are being made?
4. What could be wrong with the method?
5. Is the sample size sufficient?
6. Could the results be due to chance?
7. What alternative explanations exist?
8. Overall: Convinced? What would change your mind?
"""


# Future impact writing guidelines
FUTURE_IMPACT_GUIDELINES = """
WRITING RULES FOR FUTURE IMPACT:
- Think about practical applications
- Consider near/mid/long term horizons
- Identify which industries might adopt this
- Note research gaps that this opens
- Be speculative but grounded in the paper's contributions

Structure:
1. Current state of the field
2. What problem does this solve for practitioners?
3. Near-term (1-2 years): What gets easier/more possible?
4. Mid-term (3-5 years): What new capabilities emerge?
5. Long-term (5+ years): How might this change the field?
6. Which industries: Healthcare, finance, education, etc.?
7. What questions remain unanswered?
"""
