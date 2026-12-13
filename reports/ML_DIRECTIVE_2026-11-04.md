# Owner directive, 2026-11-04 (verbatim, as pasted by the owner)

Owner's covering line: "if it will need billion parameters i dont know you are going to help me:"

---

# Moving to Advanced Machine Learning for MNQ Intraday Trading

We have already conducted extensive research into intraday MNQ trading. We have tested numerous hypotheses, trading setups, market conditions, time-based patterns and other potential sources of trading edges. We have also established a research process and learned important lessons from strategies that failed.

Now I want us to move into a more advanced phase: **developing sophisticated machine-learning models that can discover, learn and exploit potentially profitable patterns in the MNQ market.**

I want you to approach this as a serious quantitative research and machine-learning development project, not as another exercise in creating simple trading indicators or manually inventing trading rules.

## 1. Our objective

Our objective is to develop machine-learning models capable of identifying profitable intraday trading opportunities in MNQ futures.

I want us to investigate whether machine learning can discover relationships, patterns, market conditions and combinations of information that we might not identify through traditional strategy research.

We should explore multiple approaches, develop different models where appropriate, compare their performance and determine whether any of them can produce a genuinely sustainable trading edge.

The ultimate objective is not to produce an impressive-looking model, achieve high prediction accuracy or generate hundreds of trades.

**The objective is consistent, positive net trading performance across months, with controlled risk and realistic execution assumptions.**

A model that produces only a few high-quality opportunities per day, or even fewer, is perfectly acceptable. I do not need frequent trading opportunities.

## 2. Trading instrument and constraints

These requirements are fixed:

- Instrument: MNQ futures only.
- Trading style: Intraday trading and scalping.
- Data timeframe: One-minute data as our primary trading timeframe.
- No overnight positions. All positions must be closed before the trading session ends.
- intended risk: . like 3% of the capital right?but try others to see and then we will make the decisions right) the smaller risk the better right?
- Monthly consistency is more important than the number of trades.
- We are not interested in strategies that require holding positions overnight or taking large risks to achieve profitability.

The risk limit is extremely important. We must investigate whether it is realistically achievable after commissions, exchange fees, slippage and execution uncertainty.



Do not develop a theoretically profitable strategy that cannot realistically operate within our risk constraints.

## 3. Use advanced quantitative research methodologies

I want us to investigate and apply the work and methodologies associated with Marcos López de Prado and other leading quantitative researchers.

In particular, investigate techniques such as:

- Financial machine learning.
- Feature engineering and feature discovery.
- Feature importance and selection.
- Meta-labeling.
- Triple-barrier labeling.
- Purged and embargoed cross-validation.
- Combinatorial purged cross-validation where appropriate.
- Fractional differentiation where justified.
- Sample weighting.
- Probability calibration.
- Regime detection and market-state classification.
- Ensemble learning.
- Gradient boosting and other tree-based algorithms.
- Random forests.
- Neural networks and deep learning where justified.
- Sequence models and temporal learning.
- Reinforcement learning, if there is a defensible reason to investigate it.
- Bayesian optimization and other appropriate hyperparameter optimization techniques.

These are examples, not limitations. Research additional approaches that could materially improve our ability to discover and validate an MNQ trading edge.

Do not assume that every technique is useful. Investigate what each technique does, why it might help with financial market data, its limitations and whether it makes sense for our specific objective.

## 4. Let machine learning help discover the opportunities

I do not want us to restrict ourselves to manually selecting a few indicators and asking a model to predict whether the next candle will go up or down.

I want us to investigate more advanced approaches.

For example, models could investigate:

- Relationships between recent price movements and subsequent returns.
- Volatility and changes in market activity.
- Market structure and liquidity-related information available in our data.
- Time-of-day effects.
- Opening-session behaviour.
- Overnight information and its relationship with regular trading hours.
- Market regimes.
- Momentum, reversals and changing market conditions.
- Interactions between multiple features.
- Conditions under which a trading opportunity has a higher probability of reaching a profitable target before hitting a risk limit.

Let the data and properly designed experiments help us discover potentially useful features and interactions.

AI should help us explore the feature space, identify promising relationships, optimize model parameters and investigate combinations that would be difficult to discover manually.

However, do not confuse parameter optimization with discovering a real trading edge.

A model can find statistically impressive relationships that are simply noise. We must distinguish genuine predictive information from overfitting.

## 5. Multiple specialized models

Do not assume that one model must do everything.

Investigate whether developing multiple specialized models would be more effective.

For example:

- A model that identifies the current market regime.
- A model that estimates the probability of an upward or downward opportunity.
- A model that identifies whether conditions are suitable for entering a trade.
- A model that estimates expected return and downside risk.
- A model that determines whether to trade or remain inactive.
- A model that evaluates execution conditions.

We could eventually combine specialized models into a larger decision-making system if the research supports doing so.

However, every additional model must demonstrate that it contributes something useful. Complexity alone is not an achievement.

## 6. We do not need to understand every internal calculation, but we need scientific validation

I understand that advanced AI models can be difficult to interpret completely.

For example, we can drive a car without understanding every mechanical process happening inside its engine.

I am comfortable using models whose internal decision-making is not completely interpretable, provided they demonstrate reliable performance.

I do not require every individual prediction to have a perfectly understandable explanation.

However, this does not mean we should blindly trust a black-box model.

We must understand:

- What data it receives.
- What it is predicting.
- What objective it was trained to optimize.
- How it makes trading decisions at a practical level.
- How it was trained and validated.
- Whether its performance is robust or the result of overfitting.
- Under what market conditions it fails.
- Whether its trading results remain profitable after realistic costs.

We should also investigate feature importance, model diagnostics and other available techniques to understand which information contributes to its performance.

**Our priority is demonstrated predictive and trading performance, not complete interpretability. But performance must be scientifically established.**

## 7. Data, experimentation and validation

Use our existing research infrastructure, datasets, scripts, documentation and historical experiments.

Do not discard previous work or start from scratch unnecessarily.

First understand what we have already done, what data is available, what limitations exist and which approaches have already failed.

Continue respecting our established research standards:

- MNQ remains our primary instrument.
- Use only data that is genuinely available and properly documented.
- Do not introduce unavailable information or assume that a dataset contains fields it does not.
- Do not introduce MBO-dependent strategies when the necessary MBO information is unavailable.
- Avoid look-ahead bias and data leakage.
- Prevent overlapping labels and training/validation contamination.
- Use chronological testing and appropriate purging and embargoing.
- Separate training, model selection, validation and genuinely untouched testing.
- Account for commissions, exchange fees, slippage and realistic fills.
- Test performance across different years and market regimes.
- Investigate drawdowns, losing streaks, monthly profitability, trade frequency and risk of ruin.
- Compare against appropriate baselines.
- Maintain an experiment registry so that unsuccessful experiments are documented rather than repeated.
- Never change a frozen validation set or repeatedly optimize against it.

We must not manufacture profitability by repeatedly testing thousands of configurations and selecting whichever looks best historically.

The model must demonstrate that it can generalize to data it has never seen.

## 8. Optimize for actual trading performance

Do not make prediction accuracy our primary objective.

A model with 60% directional accuracy might still lose money, while a model with lower accuracy could potentially be profitable if its expected gains and losses are favourable.

Investigate objectives that are more closely connected to actual trading performance, including:

- Expected net return per trade.
- Probability of reaching a profit target before a stop.
- Expected adverse and favourable price movement.
- Risk-adjusted returns.
- Monthly profitability.
- Maximum drawdown.
- Consistency across different market conditions.
- Performance after realistic execution costs.

The  intended risk per trade must remain central to model development.

A model should be allowed to abstain from trading when the estimated opportunity is insufficient.

No-trade decisions are just as important as entry decisions.

## 9. Explore computationally advanced approaches where justified

I want us to take advantage of modern machine-learning tools and computational resources.

Investigate whether GPU acceleration, parallel experimentation, distributed training, hyperparameter optimization and other computational approaches could help us explore more possibilities efficiently.

We should not artificially limit ourselves to simple models.

However, do not assume that bigger models, more parameters or more computational power automatically produce better trading results.

The amount of data, model complexity, training cost and ability to generalize must all be considered.

Choose architectures and computational resources based on evidence and the requirements of each experiment.

## 10. Research independently and challenge our assumptions

Do not limit your research to the methods I have mentioned.

Investigate current academic research, quantitative finance literature, reputable machine-learning research, financial machine-learning methodologies and practical approaches used by serious quantitative researchers.

Look for approaches that could be relevant to our specific MNQ intraday problem.

Do not simply agree with my ideas. If something is technically incorrect, statistically weak, economically unrealistic or unsuitable for our data, explain why and propose a better approach.

I want independent thinking, serious investigation and rigorous experimentation.

Do not invent results, claim that an approach works without testing it or present historical profitability as proof of future profitability.

## 11. First actions: inspect the project and update RESEARCH_RULES.md

Before beginning model development:

1. Thoroughly inspect the entire existing project and research infrastructure.
2. Understand our previous MNQ experiments, findings, datasets, scripts, validation methods and existing documentation.
3. Identify what we have already accomplished and what remains useful.
4. Identify missing infrastructure or weaknesses that must be addressed before advanced machine-learning experiments.
5. Completely update the existing RESEARCH_RULES.md to reflect this new research direction, our objectives, constraints, methodology, standards and development workflow.

Do not simply append a few paragraphs. Update it properly so that it becomes the central project guide for this new phase.

Preserve important historical findings and previously established research rules. Do not accidentally erase useful knowledge from earlier experiments.

## 12. Explain your complete execution plan before proceeding

After inspecting the project and updating RESEARCH_RULES.md, explain how you intend to approach this research.

I want to understand:

- What you discovered in the existing project.
- What infrastructure and data we already have.
- What additional research is necessary.
- Which machine-learning approaches you consider promising and why.
- How you will discover and select features.
- How you will train and optimize the models.
- How you will validate them without overfitting.
- How you will enforce our  risk constraint.
- How different specialized models could work together.
- What experiments you intend to conduct first.
- How we will determine whether a model is genuinely successful.

Give me a clear, technically sound roadmap from our current research stage to developing, validating and eventually paper-trading a complete machine-learning trading system.

Do not rush into coding a model simply because we have decided to use machine learning. Build the research foundation properly.

## Final instruction

I want us to take this seriously and explore the full potential of modern machine learning and quantitative research.

We have already spent considerable time testing traditional intraday MNQ hypotheses. Now I want to investigate whether advanced machine learning can discover opportunities that our previous approaches could not identify.

Be ambitious in the research, sophisticated in the methodology, computationally efficient and extremely strict about validation.

We are not trying to create the most complicated model.

**We are trying to discover and develop a model or combination of models that can consistently make money trading MNQ intraday, with a maximum intended risk of $10 per trade, without overnight exposure.**

That is the goal.
