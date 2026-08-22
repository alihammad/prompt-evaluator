# Web UI Visual Guide

## What You'll See

### Home Page (Before Evaluation)

```
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║                     🔍 Prompt Evaluator                      ║
║     Generate test cases and evaluate your AI prompts         ║
║                                                              ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  📋 TASK DEFINITION                                          ║
║  ┌──────────────────────────────────────────────────────┐   ║
║  │ Task Description *                                   │   ║
║  │ ┌──────────────────────────────────────────────────┐ │   ║
║  │ │ Describe what your prompt should accomplish...  │ │   ║
║  │ └──────────────────────────────────────────────────┘ │   ║
║  │ ⓘ What is the main task your prompt will perform?   │   ║
║  └──────────────────────────────────────────────────────┘   ║
║                                                              ║
║  📝 INPUT PARAMETERS                                        ║
║  ┌──────────────────────────────────────────────────────┐   ║
║  │ Already added:                                       │   ║
║  │ ┌─ {content} — The text to analyze      [Remove] ─┐ │   ║
║  │ └─ {topic} — The topic to focus on      [Remove] ─┘ │   ║
║  │                                                      │   ║
║  │ Add another parameter:                               │   ║
║  │ ┌──────────────────┐ ┌──────────────────────────┐   │   ║
║  │ │ Parameter name   │ │ Description              │   │   ║
║  │ └──────────────────┘ └──────────────────────────┘   │   ║
║  │ [+ Add Parameter]                                    │   ║
║  └──────────────────────────────────────────────────────┘   ║
║                                                              ║
║  ⚙️ EVALUATION SETTINGS                                    ║
║  ┌──────────────────────────────────────────────────────┐   ║
║  │ Number of Test Cases *         [3]                   │   ║
║  │ ⓘ Generate 1-20 diverse test cases (default: 3)     │   ║
║  │                                                      │   ║
║  │ Extra Grading Criteria (Optional)                    │   ║
║  │ ┌──────────────────────────────────────────────────┐ │   ║
║  │ │ Any special requirements for grading?           │ │   ║
║  │ │ (e.g., 'MANDATORY: Must be under 100 words')    │ │   ║
║  │ └──────────────────────────────────────────────────┘ │   ║
║  │ ⓘ Leave empty to use default criteria               │   ║
║  └──────────────────────────────────────────────────────┘   ║
║                                                              ║
║  ✍️ YOUR PROMPT TEMPLATE                                   ║
║  ┌──────────────────────────────────────────────────────┐   ║
║  │ Prompt Template *                                    │   ║
║  │ ┌──────────────────────────────────────────────────┐ │   ║
║  │ │ Extract topics from:                            │ │   ║
║  │ │                                                  │ │   ║
║  │ │ {content}                                       │ │   ║
║  │ │                                                  │ │   ║
║  │ │ Focus on: {topic}                               │ │   ║
║  │ └──────────────────────────────────────────────────┘ │   ║
║  │ ⓘ Use {parameter_name} to reference inputs           │   ║
║  └──────────────────────────────────────────────────────┘   ║
║                                                              ║
║                  [Start Evaluation]                         ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
```

### During Evaluation

```
╔══════════════════════════════════════════════════════════════╗
║                   🔍 Prompt Evaluator                        ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║                                                              ║
║                          ⟳ (spinning)                        ║
║                    Generating test cases...                  ║
║                                                              ║
║                    [████░░░░░░░] 35%                         ║
║                                                              ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
```

### After Evaluation

```
╔══════════════════════════════════════════════════════════════╗
║                   🔍 Prompt Evaluator                        ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║                   ✓ Evaluation Complete                      ║
║                                                              ║
║  ┌─────────┬─────────┬──────────┬──────────┐               ║
║  │ Total   │ Avg     │ Pass     │ Score    │               ║
║  │ Cases   │ Score   │ Rate     │ Range    │               ║
║  │         │         │          │          │               ║
║  │    5    │  7.2    │ 80.0%    │  5 - 9   │               ║
║  └─────────┴─────────┴──────────┴──────────┘               ║
║                                                              ║
║  📥 Download Results                                        ║
║  ┌──────────────────────────────────────────────────────┐   ║
║  │ 📊 JSON Results                                      │   ║
║  │    Detailed test results in JSON format              │   ║
║  │                                                      │   ║
║  │ 📄 HTML Report                                       │   ║
║  │    Interactive report with all details               │   ║
║  └──────────────────────────────────────────────────────┘   ║
║                                                              ║
║              [← Run Another Evaluation]                      ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
```

## Color Palette

| Element | Color | Hex |
|---------|-------|-----|
| Background | Light Blue-Gray Gradient | #f5f7fa to #c3cfe2 |
| Card Background | Pure White | #ffffff |
| Primary Text | Dark Gray | #2c3e50 |
| Secondary Text | Medium Gray | #7f8c8d |
| Primary Button | Bright Blue | #3498db |
| Success Box | Soft Blue | #ecf0f1 |
| Border | Light Gray | #ecf0f1 |
| Input Background | Off-White | #fafbfc |
| Focus Ring | Light Blue | rgba(52, 152, 219, 0.1) |

## Form Elements

### Input Fields
- **Type**: Text area or text input
- **Border**: 1.5px solid light gray
- **Corner**: Rounded 6px
- **Focus**: Blue border + light blue glow
- **Background**: Shifts from light to white on focus

### Buttons

**Primary (Blue)**
```
┌────────────────────────┐
│  Start Evaluation      │
└────────────────────────┘
  Hover: Darker blue with shadow
  Active: Pressed effect
  Disabled: Gray
```

**Secondary (Gray)**
```
┌────────────────────────┐
│  ← Run Another         │
│    Evaluation          │
└────────────────────────┘
  Hover: Slightly darker gray
```

**Add Parameter (Green)**
```
┌─────────────────┐
│  + Add          │
│    Parameter    │
└─────────────────┘
  Hover: Darker green
  Small padding
```

### Result Boxes
```
┌──────────────────┐
│ Total Test Cases │
│                  │
│        5         │
└──────────────────┘
Soft gradient background with subtle shadow
```

## Responsive Design

### Desktop (> 768px)
- Two-column parameter input
- Full-width form
- Multiple columns in results grid

### Tablet (768px)
- Single-column inputs
- Full-width form
- Two-column results grid

### Mobile (< 480px)
- Single column everywhere
- Larger touch targets
- Full-width buttons

## Animation Effects

1. **Loading Spinner**
   - Smooth 360° rotation
   - 1-second animation cycle
   - Uses CSS keyframes

2. **Progress Bar**
   - Smooth width transition (0.3s)
   - Gradient from left to right

3. **Button Hover**
   - Color shift (0.3s transition)
   - Shadow appears on hover
   - Slight scale effect

4. **Input Focus**
   - Border color change (0.3s)
   - Box shadow appears (0.3s)
   - Background color shifts

5. **Form Visibility**
   - Fade in/out of sections
   - Loading shown, form hidden during evaluation
   - Results shown on completion

## Accessibility Features

- ✓ Semantic HTML structure
- ✓ Proper color contrast (WCAG AA)
- ✓ Form labels linked to inputs
- ✓ Helper text for guidance
- ✓ Error messages clear and visible
- ✓ Keyboard navigation supported
- ✓ Tab order logical
- ✓ Focus indicators visible

## Download Links

```
📊 JSON Results
   ↓
   Downloads: results_20240817_143022.json
   
📄 HTML Report  
   ↓
   Opens: evaluation_outputs/report_20240817_143022.html
   (in new browser tab)
```

## Error Messages

```
╔════════════════════════════════════════════╗
║ ✗ Task description is required            ║
╚════════════════════════════════════════════╝
  - Soft red background (#fadbd8)
  - Red left border (#e74c3c)
  - Dark red text (#c0392b)
  - Auto-hide after 5 seconds
```

## Status Messages During Evaluation

- "Generating test cases..." (0-30%)
- "Defining prompt function..." (30%)
- "Running evaluation..." (30-90%)
- "Finalizing results..." (90-100%)

## Browser Window Size

- **Minimum**: 320px wide (mobile)
- **Maximum**: 900px content width (desktop)
- **Responsive**: Adapts to all sizes
- **Viewport**: Includes proper meta viewport tag

## Loading States

- Form disabled during evaluation
- Spinner visible with message
- Progress percentage shown
- Cannot submit again until complete

## Success Indicators

- ✓ Green check mark next to "Evaluation Complete"
- ✓ Result boxes display with clear values
- ✓ Download links become active
- ✓ "Run Another Evaluation" button appears

## Data Validation

**Before Submission:**
- Task description: Required, non-empty
- Parameters: At least 1, unique names
- Test cases: 1-20 range, numeric
- Prompt template: Required, non-empty

**On Server:**
- All inputs re-validated
- Type checking enforced
- Size limits applied
- Malicious input sanitized

## Session Management

- Each evaluation gets unique timestamp
- Files stored with timestamp: `results_YYYYMMDD_HHMMSS.json`
- Multiple evaluations don't interfere
- Old results remain in `evaluation_outputs/`
- No server-side session data needed

---

**Total UI Components**
- 1 main container
- 6 form sections
- 15+ form inputs
- 3 buttons (primary, secondary, add)
- 4 result summary boxes
- 2 download links
- 1 loading spinner
- 1 progress bar
- Error message area

**All optimized for speed and usability! 🎨**
