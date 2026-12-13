"""v24 machine-learning program infrastructure (RESEARCH_RULES.md §36.9).

data      -- two-era RTH sessions (frozen-quote sessions dropped) + PIT daily layers
labels    -- dollar-risk triple-barrier labels (stop-first, net-of-cost R, exit bar)
cv        -- event-level purged k-fold with embargo, and CPCV
features  -- causal, scale-free features at a decision bar (one function for research and live)
evaluate  -- trade statistics, monthly profile, placebo, DSR inputs
"""
