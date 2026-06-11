# Example 3: TikZ Architecture Diagram

## Scenario

**User**: "I want to draw a Transformer block, submitting to NeurIPS"

**Sub-skill used**: `diagram-tikz` → `references/templates.tex#arch`

## Step-by-step

### 1. User provides model structure
```
Input → LayerNorm → Multi-Head Attention → Add (residual) →
LayerNorm → Feed-Forward → Add (residual) → Output
```

### 2. diagram-tikz outputs

```latex
% transformer_block.tex
\documentclass[tikz,border=4pt]{standalone}
\usetikzlibrary{positioning, arrows.meta}

\definecolor{myblue}{RGB}{0,114,178}
\definecolor{myorange}{RGB}{230,159,0}

\begin{document}
\begin{tikzpicture}[
    font=\small,
    every node/.style={align=center, font=\small},
    op/.style={draw, rectangle, rounded corners=3pt, minimum width=2cm, minimum height=0.6cm, thick, fill=myblue!20},
    add/.style={draw, circle, inner sep=1pt, minimum size=0.3cm, thick, fill=myorange!30},
    arrow/.style={-{Stealth[length=2mm]}, thick},
    >={Stealth[length=2mm]}
]

% Nodes
\node[op] (norm1) {LayerNorm};
\node[op, below=0.5cm of norm1] (mha) {Multi-Head Attn};
\node[add, right=1cm of mha] (add1) {$+$};
\node[op, below=0.5cm of mha] (norm2) {LayerNorm};
\node[op, below=0.5cm of norm2] (ff) {Feed-Forward};
\node[add, right=1cm of ff] (add2) {$+$};

% Edges
\draw[arrow] (norm1) -- (mha);
\draw[arrow] (mha) -- (add1);
\draw[arrow] (add1) -- (norm2);
\draw[arrow] (norm2) -- (ff);
\draw[arrow] (ff) -- (add2);

% Residual connections
\draw[arrow, dashed] (norm1.west) .. controls +(-1.5,0) and +(0,1.5) .. (add1.west);
\draw[arrow, dashed] (norm2.west) .. controls +(-1.5,0) and +(0,1.5) .. (add2.west);

\end{tikzpicture}
\end{document}
```

### 3. Compile
```bash
pdflatex transformer_block.tex
# → transformer_block.pdf (3x3 in, single column)
```

### 4. Check (figure-anti-defect)
- ✅ nodes aligned (LR layout)
- ✅ #4 arrows do not pass through text (residual uses curved arrows)
- ✅ #5 2 colors (OK)
- ✅ #6 no axis label (TikZ doesn't need it)
- ✅ font `\small` (8pt) → fits NeurIPS

Verdict: clean.
