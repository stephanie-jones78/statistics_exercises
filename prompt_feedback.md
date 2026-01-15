# Prompt Log & Feedback Analysis

## Your Original Prompt

**Date**: 2026-01-15
**Context**: Initial project setup request

### Full Prompt Text
```
I would like you to write a very simple script that a user can run through the command
line, that calls the Claude API. It should do the following (1) ask the user for their
name, (2) print, "Good morning/afternoon/evening" based on the time of day, [user's
input name], (3) ask, how can I help you today and provide the following options,
(1) show me the weather, (2) show me today's top headlines, (3) give me a Claude
feature of the day and quick 5 minute lesson on it, or (4) let's go for all three.
I would like you to document my token usage for this prompt and all prompts on this
project going forward, create a very simple readme.md file for a user running this.
There should be very minimal if any external libraries used as they may be difficult
to download with admin privileges. Also create a log of all of my prompts and provide
concise feedback on how to make them better. Finally provide suggestions on next steps
in automating this and building it out for a non-technical user to run, no code.
```

---

## Analysis & Feedback

### ✅ What Worked Well

1. **Clear Structure**: The numbered list (1, 2, 3, 4) made requirements easy to parse
2. **Specific Details**: Mentioned time-of-day greetings, menu options, and constraints
3. **Context Provided**: Explained the admin privileges constraint, which is crucial
4. **Complete Scope**: Included documentation, logging, and next-steps requirements
5. **Target Audience**: Specified "non-technical user" for automation suggestions

### ⚠️ Areas for Improvement

#### 1. **Conflicting Numbering**
**Issue**: Used "(1)" twice - once for the main features and again for menu options
```
(1) ask the user for their name... (3) ask, how can I help you today and provide
the following options, (1) show me the weather, (2) show me today's top headlines...
```

**Better Approach**:
```
Main features:
1. Ask user for their name
2. Print time-appropriate greeting
3. Show menu with options:
   a. Show me the weather
   b. Show me today's top headlines
   c. Claude feature lesson
   d. All three options

Additional requirements:
- Document token usage
- Create README.md
- Minimize external dependencies
- Log prompts with feedback
- Suggest automation approaches
```

#### 2. **Run-on Sentence**
**Issue**: The entire prompt is essentially 3-4 very long sentences

**Better Approach**: Break into distinct sections with headers
```markdown
## Primary Objective
Create a CLI script that calls the Claude API

## Core Features
1. User name input
2. Time-based greeting
3. Interactive menu system
[...]

## Technical Constraints
- Minimal external libraries (admin access limitations)
- Python preferred

## Documentation Needs
- README.md for end users
- Token usage tracking
- Prompt logging system
```

#### 3. **Ambiguous "All Prompts on This Project"**
**Issue**: "document my token usage for this prompt and all prompts on this project going forward"

**Clarification Needed**: Does this mean:
- A) All API calls the CLI script makes? ✓ (What was implemented)
- B) All prompts YOU send to me in future conversations?
- C) Both?

**Better Phrasing**:
```
"Track token usage for all Claude API calls made by the script, and maintain
a running log across multiple user sessions."
```

#### 4. **Feature Implementation Details Missing**
**Issue**: No specification for HOW the features should work

**Questions That Could Be Clarified**:
- Should weather/headlines use real APIs or mock data?
- What specific Claude features should be taught?
- Should the script loop or exit after one interaction?
- Where should logs be stored?

**Better Approach**:
```
Weather option: Generate helpful weather-checking advice (since real-time
data isn't available without additional APIs)

Headlines: Provide interesting tech/science conversation starters

Claude features: Rotate through practical API features with code examples

User flow: Allow multiple interactions in one session, with option to exit
```

#### 5. **"No Code" Clarification**
**Issue**: "suggest... for a non-technical user to run, no code"

**Interpretation Challenge**: Does "no code" mean:
- The suggestions should avoid requiring the user to code? ✓ (Likely intent)
- The suggestions themselves shouldn't include code examples?

**Better Phrasing**:
```
"Provide suggestions for packaging this as a no-code solution that
non-technical users can run without installing Python or dependencies."
```

---

## Improved Version of Your Prompt

### Option A: Concise & Structured
```markdown
Create a Python CLI assistant that calls the Claude API with these features:

**Core Functionality:**
1. Prompt for user's name
2. Display time-appropriate greeting (morning/afternoon/evening)
3. Present interactive menu:
   a. Weather information
   b. Top headlines
   c. Claude feature lesson (5-min format)
   d. All three options
4. Track and log all token usage
5. Log all prompts for later analysis

**Technical Requirements:**
- Minimal external libraries (user has limited admin access)
- Use only Python stdlib + Anthropic SDK if possible
- Include error handling for missing dependencies

**Documentation:**
- README.md with setup instructions for restricted environments
- Prompt feedback analysis (this prompt + future usage)
- Automation suggestions for non-technical deployment

**Deliverables:**
- Executable Python script
- README with troubleshooting
- Token usage log file
- Prompt improvement guide
- No-code deployment suggestions
```

### Option B: Ultra-Concise
```markdown
Create a Python CLI script that:
1. Greets user by name with time-based greeting (morning/afternoon/evening)
2. Offers menu: weather / headlines / Claude feature lesson / all three
3. Tracks token usage across sessions
4. Works with minimal dependencies (admin access limited)

Also provide:
- README for setup on restricted systems
- Prompt logging & improvement feedback
- No-code deployment suggestions for non-technical users
```

---

## Prompt Engineering Tips

### 🎯 Best Practices Applied to Your Request

1. **Use Hierarchical Structure**
   - Break complex requests into sections
   - Use headers, bullet points, and numbering consistently
   - Separate features from constraints from deliverables

2. **Be Explicit About Ambiguities**
   - State assumptions: "Assume user has Python 3.6+ installed"
   - Clarify scope: "Real-time weather requires external API, so use placeholder content"
   - Define success: "Script should run successfully with only `pip install --user anthropic`"

3. **Provide Context Early**
   - Lead with "admin access limitation" since it affects architecture
   - Mention target audience (non-technical users) upfront

4. **Separate "What" from "How"**
   - What: "Track token usage"
   - How: "Store in JSON file with timestamps and cumulative totals"

5. **Use Examples When Helpful**
   ```
   "Create a greeting system that prints:
   - 'Good morning' (5am-11:59am)
   - 'Good afternoon' (12pm-4:59pm)
   - 'Good evening' (5pm-4:59am)"
   ```

### 📊 Prompt Scoring

| Criteria | Score | Notes |
|----------|-------|-------|
| Clarity | 8/10 | Clear intent, minor numbering confusion |
| Completeness | 9/10 | Covered features, constraints, and documentation |
| Structure | 6/10 | Run-on sentences, could use better formatting |
| Specificity | 7/10 | Some ambiguity in implementation details |
| Actionability | 9/10 | Very actionable, clear deliverables |
| **Overall** | **7.8/10** | **Strong prompt with room for structural improvement** |

---

## Template for Future Prompts

```markdown
## Objective
[One-sentence description of what you want]

## Core Requirements
1. [Feature 1]
2. [Feature 2]
3. [Feature 3]

## Technical Constraints
- [Constraint 1: e.g., limited dependencies]
- [Constraint 2: e.g., must work offline]

## Context & Background
[Why you need this, what problem it solves, who will use it]

## Deliverables
- [ ] [File 1: description]
- [ ] [File 2: description]
- [ ] [Documentation]

## Success Criteria
[How you'll know it's done right]

## Open Questions
[Anything you're unsure about or want suggestions on]
```

---

## Key Takeaways

### For Your Next Prompt ✨

1. **Use consistent numbering/lettering** - Don't restart numbering mid-prompt
2. **Break long sentences** into bullet points or separate lines
3. **Add section headers** to organize complex requests
4. **State assumptions explicitly** rather than implying them
5. **Clarify ambiguous phrases** like "all prompts on this project"

### Your Prompt Was Already Strong Because:

- ✅ You provided clear, specific requirements
- ✅ You mentioned important constraints (admin access)
- ✅ You thought ahead about documentation and user experience
- ✅ You requested feedback (meta-cognitive approach)
- ✅ You included success criteria (non-technical users can run it)

---

## Next Prompt Suggestions

If you continue working on this project, structure your prompts like:

```markdown
**Context**: [Briefly reference previous work]
"Continuing from the Claude CLI assistant..."

**New Request**: [What you want to add/change]
"Add a settings file where users can configure..."

**Constraints**: [Any new limitations]
"Must maintain backward compatibility with existing logs..."

**Questions**: [What you're unsure about]
"Should settings be JSON or YAML? Which is easier for non-technical users?"
```

This keeps conversations focused while building on previous context.

---

## Log Template for Future Sessions

As you continue using the CLI script, track your prompts in this format:

| Date | Prompt | Token Usage | Effectiveness | Improvements |
|------|--------|-------------|---------------|--------------|
| 2026-01-15 | [Original setup] | ~20k input | 9/10 | Better structure |
| [Future] | [Your next prompt] | [Tokens] | [Score] | [Notes] |

This creates a feedback loop for continuous improvement.
