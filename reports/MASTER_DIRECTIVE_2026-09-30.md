MASTER DIRECTIVE TO THE AI ASSISTANT
Rebuild RESEARCH_RULES.md for a Maximum-Discovery, Maximum-Rigor MNQ Research Program

(Owner's directive, received 2026-09-30; saved verbatim as the source for RESEARCH_RULES.md v23.x and for scripts/verify_rules_against_directive.py.)

You are not being asked to make superficial edits to the existing RESEARCH_RULES.md.
You are being asked to rebuild the research operating system for the entire MNQ research program.
The objective is not to make it easier to find positive results.
The objective is to create a framework that simultaneously:
maximizes the probability of discovering a genuinely exploitable MNQ edge;
minimizes false discoveries, overfitting, lookahead, leakage, selection bias, and self-deception;
allows genuinely novel mechanisms to be discovered even when we do not understand them beforehand;
preserves strict scientific discipline after a candidate is discovered;
turns a validated phenomenon into a realistic tradable strategy only when it survives costs, execution, risk, sizing, and robustness;
remains understandable and operational enough that another AI can follow it without being confused by accumulated historical instructions.
The central research question is:
Is there a large, exploitable, repeatable MNQ edge that our previous research architecture has systematically failed to see?
Do not optimize the framework for producing a positive answer.
Optimize it for correctly answering that question.

1. PRIMARY OBJECTIVE: MNQ SPECIALIZATION
For this research program, MNQ is the primary instrument.
Do not allow the framework to become distracted by broad multi-asset research merely because other markets are available.
XAU/USD or other instruments may be researched only when there is a clearly documented reason to do so, but they are not allowed to consume the primary research bandwidth intended for MNQ.
The current goal is specialization.
We want to investigate whether one instrument can contain enough exploitable structure to support a serious intraday trading program.
Therefore:
MNQ receives first priority in data, research design, hypothesis generation, computation, validation, and strategy engineering.
Do not interpret this as permission to narrow the information universe.
Quite the opposite.
We want to study everything observable that can drive MNQ.

2. THE CORE PHILOSOPHY
The old framework was extremely strong at preventing self-deception.
Keep that strength.
However, the new framework must also be optimized for discovery.
The fundamental distinction is:
Anti-self-deception and maximum discovery are separate objectives. We need both.
The old framework was heavily optimized toward:
"Don't fool ourselves."
The new framework must add equal emphasis on:
"Don't systematically prevent ourselves from seeing something genuinely new."
Therefore:
Never weaken:
no lookahead;
point-in-time information;
causal availability;
timestamp integrity;
data-quality checks;
cost realism;
out-of-sample validation;
frozen validation;
robustness;
no cherry-picking;
no changing rules after validation;
no martingale;
no revenge sizing;
no averaging-down logic disguised as risk management;
realistic execution;
realistic liquidity;
realistic position sizing.
These are non-negotiable.

3. DISCOVERY MUST BE BROADER THAN THE OLD FRAMEWORK
The discovery universe must be deliberately broad.
We are allowed to investigate:
known mechanisms;
unknown anomalies;
data-driven states;
nonlinear relationships;
conditional interactions;
cross-market relationships;
order flow;
options;
volatility;
market internals;
positioning;
liquidity;
event reactions;
scheduled flows;
market structure;
regime changes;
participant behavior;
different holding horizons;
combinations of information layers;
information that is not represented in ordinary OHLC.
The purpose is not to test random combinations blindly.
The purpose is to avoid building a research system where we can only discover phenomena that we already know how to imagine.

4. ADD A FORMAL "DISCOVERY ESCAPE HATCH"
The new RESEARCH_RULES.md MUST contain an explicit principle similar to:
The framework must not restrict discovery to hypotheses that are already theoretically expected. Structured exploratory anomaly detection is permitted. A relationship discovered without a prior mechanism is not automatically an edge and cannot be deployed directly. It becomes a candidate requiring independent confirmation, falsification, robustness testing, and subsequent mechanism investigation.
This is extremely important.
We must be allowed to discover:
"X appears to predict Y."
before we know:
"Why does X predict Y?"
Do not automatically reject an empirical phenomenon because its mechanism is unresolved.
Instead classify it appropriately.
For example:
STATISTICALLY INTERESTING / MECHANISM UNRESOLVED
Then investigate:
whether the relationship survives;
whether it is causal or merely correlated;
whether it is an artifact;
whether it persists out of sample;
whether it is economically tradable;
what mechanism could plausibly explain it.

5. SEPARATE DISCOVERY FROM CONFIRMATION
This is one of the most important architectural changes.
The new framework MUST distinguish at least four layers:
Layer 1 — Discovery
Purpose:
Find potentially interesting phenomena.
This can be extremely broad.
Exploration may involve hundreds or thousands of tests.
However:
Discovery results are not confirmatory evidence.
Do not use discovery p-values as if they were pre-registered confirmation.
Do not claim statistical significance simply because an exploratory search found p < 0.05.
Layer 2 — Candidate Selection
Purpose:
Decide which discoveries deserve formal investigation.
A candidate does not need to have a perfectly understood mechanism.
Minimum requirements should include things such as:
economically interesting effect;
sufficient observations;
plausible real-time observability;
no obvious leakage;
reasonable data quality;
preliminary stability;
plausible ability to convert into a tradable rule;
sufficiently interesting MAE/MFE or directional behavior.
Candidate selection must be logged.
Layer 3 — Sealed Confirmation
Once a candidate is frozen:
The confirmation dataset must become genuinely untouched.
This is critical.
If a dataset has already been repeatedly inspected during discovery, it is NOT a clean validation dataset.
Therefore establish a real hierarchy such as:
Discovery data
→ exploratory research
→ candidate selection
→ candidate freeze
→ sealed validation data
→ one-shot confirmation
→ independent forward/era replication
The validation dataset must not secretly influence discovery.
Layer 4 — Strategy Engineering
Only after the phenomenon survives appropriate confirmation should we optimize:
exact entry;
exact stop;
exact exit;
trade management;
execution;
position sizing;
risk limits;
scaling;
capital requirements;
drawdown;
monthly distribution;
paper trading;
live deployment.

6. MULTIPLE-TESTING ACCOUNTING MUST BE REBUILT
The old framework has a tension between:
a relatively small formal trial budget;
and a potentially enormous discovery process.
Do not solve this by making every exploratory test consume the formal confirmation budget.
That would cripple discovery.
Instead create two explicit statistical universes.
Discovery universe
May be very large.
All exploration must be logged.
Discovery results are treated as exploratory.
They cannot be presented as independent confirmatory evidence.
Confirmation universe
Much smaller.
Once a candidate is frozen, its confirmation procedure is pre-specified.
The confirmation dataset is sealed.
The test is then evaluated under the appropriate statistical framework.
The framework must explain exactly how exploratory selection affects subsequent inference.
Do not pretend that renaming exploratory tests as "Track B," "discovery," or "free exploration" magically removes selection bias.
It does not.
But also do not make discovery impossible by forcing every exploratory idea into the final confirmation budget.

7. "THEORY BEFORE STATISTICS" MUST BE REFORMULATED
Do NOT require every discovery to have a fully developed mechanism before it can be tested.
Instead distinguish:
Theory-guided discovery
A hypothesis is motivated by a known or plausible mechanism.
Example:
Dealer positioning may affect intraday price response.
Structured anomaly discovery
The data identifies an unusual relationship that was not fully predicted beforehand.
Example:
A previously unconsidered combination of market-state variables produces an unusually stable conditional distribution.
Both are legitimate discovery methods.
However:
Structured anomaly discoveries receive a higher confirmation burden.
The absence of a known mechanism does not automatically kill the candidate.

8. "NAME THE LOSER" SHOULD BECOME A MECHANISM INVESTIGATION TOOL
The old principle of requiring a structurally likely losing counterparty is useful.
Keep it.
But do not make it an absolute discovery gate.
A phenomenon may be real before we understand its mechanism.
Therefore use:
Stage A
Detect phenomenon.
Stage B
Investigate mechanism.
Stage C
Identify likely counterparty / economic mechanism.
Stage D
Identify falsification conditions.
Stage E
Test whether the mechanism's predictions actually hold.
A candidate with unresolved mechanism should be classified as:
Mechanism unresolved
rather than automatically:
NULL.

9. DO NOT FORCE A FIXED HOLDING HORIZON
The discovery process must not be psychologically or structurally limited to:
1 minute;
2 minutes;
3 minutes;
5 minutes;
10 minutes;
15 minutes;
30 minutes;
60 minutes.
Those horizons can be useful engineering checkpoints.
They must NOT define the discovery universe.
The framework should ask:
What is the natural horizon of this phenomenon?
Possible horizons include:
seconds;
minutes;
tens of minutes;
90 minutes;
2 hours;
opening-to-close;
event-to-close;
session-to-session;
overnight-context to RTH;
multi-session.
If a phenomenon is real but naturally lasts two hours, do not falsely conclude that it has no edge because it cannot be compressed into a five-minute scalp.
Instead classify:
Valid phenomenon, incompatible with current intraday objective
if appropriate.
This is very different from:
No edge exists.

10. DISTINGUISH THREE DIFFERENT QUESTIONS
The framework must never confuse these:
Question 1
Does a market phenomenon exist?
Question 2
Is the phenomenon robust and repeatable?
Question 3
Can we turn it into a profitable tradable strategy under realistic costs and execution?
These are not the same question.
Use a hierarchy such as:
Level 1 — Signal Detected
Interesting evidence exists.
Level 2 — Robust Phenomenon
It survives genuine out-of-sample testing and robustness checks.
Level 3 — Tradable Strategy
It survives:
transaction costs;
slippage;
execution;
liquidity;
MAE;
MFE;
stops;
exits;
sizing;
drawdown;
realistic capital constraints.
Only Level 3 is a deployable strategy.

11. DO NOT CONFUSE "NO SCALP EDGE" WITH "NO MNQ EDGE"
This distinction must be explicit.
If a phenomenon exists but naturally operates over:
90 minutes;
2 hours;
a session;
event-to-close;
multi-session context;
that does not mean MNQ has no edge.
It means:
MNQ may not have an edge compatible with the specific small-stop scalp objective.
The framework must report these conclusions separately.

12. REDEFINE THE RAW-EDGE → ENTRY SEQUENCE
The old sequence:
raw edge → entry → execution
is too restrictive for some market mechanisms.
A better architecture is:
MARKET STATE → EVENT → MARKET REACTION → TIMING → ENTRY → RISK → EXIT
The reaction itself may contain the predictive information.
For example:
Event alone = no edge
but:
Event + immediate reaction + absorption + failure to continue = edge
Therefore the framework must allow the combination of:
state;
event;
reaction;
timing
to constitute the actual mechanism.
Do not require the event alone to have unconditional predictive power.

13. BUILD A COMPLETE MNQ INFORMATION-LAYER INVENTORY
Do not organize the research only around datasets.
Organize it around:
What information about the market could provide a temporary predictive advantage?
Create a systematic inventory.
At minimum investigate the following information layers.
A. Price
OHLC;
returns;
ranges;
gaps;
volatility;
realized volatility;
trend;
mean reversion;
market structure;
highs/lows;
value areas;
VWAP;
auction structure.
B. Trading Activity
volume;
trade count;
volume imbalance;
aggressive activity;
trade intensity;
participation changes.
C. Liquidity
spread;
depth;
liquidity changes;
order-book imbalance;
queue behavior;
absorption;
liquidity withdrawal;
replenishment.
D. Order Flow / MBO
Where reliable historical coverage exists:
MBO;
queue dynamics;
aggressive orders;
cancellations;
replenishment;
iceberg-like behavior;
absorption;
sweep behavior;
microstructure reactions.
Do not abandon MBO simply because one historical coverage gap exists.
Instead map:
available years;
unavailable years;
alternative data sources;
partial validation possibilities;
live-forward collection possibilities.
E. Options
Investigate:
implied volatility;
realized vs implied volatility;
skew;
term structure;
open interest;
strike concentration;
gamma-related positioning proxies;
dealer positioning proxies;
0DTE structure;
options volume;
put/call structure;
trade direction where available;
volatility-surface shape;
changes in positioning.
Do not assume options data is automatically useful.
Test it.
But do not exclude it simply because OHLC is easier.
F. Futures Structure
Investigate:
basis;
calendar spreads;
roll behavior;
futures curve;
contract relationships;
overnight structure;
cash/futures relationships.
G. Cross-Market Information
Potentially relevant information includes:
ES;
NQ;
MNQ;
Treasury futures;
VIX-related instruments;
volatility futures;
major equity ETFs;
sector ETFs;
USD;
rates;
commodities;
correlated futures;
market breadth;
dispersion.
Do not assume correlation equals causation.
Test whether the information adds incremental predictive value.
H. Market Internals
Investigate where reliable data exists:
breadth;
advance/decline;
sector breadth;
constituent participation;
dispersion;
index concentration;
relative strength;
market-wide participation.
I. Positioning
Potential information:
COT;
open interest;
futures positioning;
options positioning;
dealer-related proxies;
institutional positioning proxies;
retail positioning where reliable.
J. Scheduled Flows
Investigate:
index rebalances;
options expiration;
futures expiration;
settlement;
auction-related flows;
scheduled institutional flows;
known market-calendar structures.
K. Macro / Economic Information
Investigate:
economic releases;
rates;
inflation;
employment;
growth;
monetary policy;
liquidity conditions;
macro regime.
But respect point-in-time availability.
L. News
News must be treated as a real-time information stream, not as a convenient historical label copied from a modern released-events database.

14. CRITICAL RULE FOR NEWS, CALENDARS, COT, AND OTHER TIME-VARYING DATA
This is extremely important.
When historical information is used, do NOT blindly use today's finalized/revised database as though that exact information was known to the trader at the historical decision time.
We need:
point-in-time reconstruction.
For news:
Do not simply use a historical "event released at X" table if it does not accurately reconstruct what was observable at that time.
Instead, where feasible:
reconstruct the actual announcement;
preserve the original timestamp;
preserve the information that was actually available;
distinguish scheduled time from actual publication time;
distinguish first publication from later revisions;
avoid using revised values that were not known at the decision time;
preserve the information state as it existed then.
For economic calendars:
Track:
scheduled release timestamp;
actual release timestamp;
consensus available beforehand;
previous value available beforehand;
released value;
revision;
first-known timestamp;
later revisions.
Do not accidentally give the strategy information from the future.
For COT:
Use the actual publication schedule and information availability.
Do not label a report according to the period it describes and accidentally allow the strategy to know it before publication.
The relevant timestamp is:
When could the trader actually know this information?
not:
"What period does the report describe?"

15. CREATE AN INFORMATION-AVAILABILITY LEDGER
Every non-price data source must have an explicit availability ledger.
For every feature record:
source;
observation timestamp;
publication timestamp;
first-known timestamp;
revision timestamp if applicable;
data retrieval timestamp;
whether revisions exist;
whether survivorship/reconstruction issues exist;
whether the value was actually observable at the decision time.
The rule is:
The strategy can only use information whose first-known timestamp is at or before the decision timestamp.
No exceptions.

16. NEWS DATA SHOULD BE TREATED AS A STREAM
For news research, think like a live trading system.
The model should receive:
what was known at time t
rather than:
what the finalized historical news database now says happened.
Potential representations include:
announcement occurrence;
timestamp;
category;
surprise;
direction;
language/sentiment only if reliably timestamped;
market reaction;
reaction speed;
follow-through;
reversal;
cross-market response.
Do not assume news itself creates the edge.
The edge may be:
news → market reaction → failure/continuation → entry.

17. DO NOT USE RELEASED DATA TO CREATE ARTIFICIAL PERFECT HISTORY
This applies broadly.
Examples:
economic revisions;
COT;
earnings;
corporate actions;
index membership;
volatility data;
options data;
macro data;
news classifications.
Always ask:
"Would the trader have known this exact value at that exact moment?"
If no:
it is not available for that historical decision.

18. MARKET-STATE RESEARCH MUST BECOME CENTRAL
Do not keep testing unconditional relationships forever.
A phenomenon may be weak on average but strong under a particular state.
Search systematically for:
volatility regime;
trend regime;
liquidity regime;
time-of-day;
overnight condition;
opening condition;
options regime;
rates regime;
breadth regime;
positioning regime;
event regime;
market stress;
compression/expansion;
directional persistence;
range environment.
But avoid uncontrolled combinatorial mining.
Use a structured hierarchy.

19. INTERACTIONS MUST BE DISCOVERABLE
Do not assume:
feature A has no edge
means:
A is useless.
The edge may be:
A × B
or:
A × B × state
or:
event × reaction × state.
Therefore discovery should investigate interactions.
However:
log every candidate family;
prevent confirmation leakage;
avoid unlimited post-hoc optimization;
require independent confirmation.

20. DO NOT TURN EVERY INTERACTION INTO A FREE PARAMETER SEARCH
Interaction discovery must be structured.
Use:
economically meaningful groups;
pre-defined feature families;
state partitions;
monotonicity checks;
out-of-sample confirmation;
stability checks.
Do not allow:
"try everything until something works."
The framework must distinguish:
structured exploration
from:
unbounded parameter fishing.

21. MAE/MFE MUST BE CENTRAL FROM THE BEGINNING
Do not judge an edge only by average return.
For every serious candidate investigate:
MAE;
MFE;
time-to-MFE;
time-to-MAE;
favorable excursion distribution;
adverse excursion distribution;
hit rates at multiple targets;
conditional excursion;
path dependency;
stop sensitivity;
exit sensitivity.
A small average price effect can still be useful if:
MFE occurs quickly;
MAE is small;
hit probability is strong;
costs are manageable.
Conversely, a large average effect can be unusable if:
MAE is too large;
the path is too volatile;
the edge requires impossible execution.

22. RISK MANAGEMENT MUST BE PART OF THE RESEARCH, NOT AN AFTERTHOUGHT
Once a candidate survives phenomenon-level validation, investigate:
fixed risk per trade;
volatility-adjusted risk;
stop placement;
stop distance;
expected value;
expected drawdown;
losing streaks;
daily loss limits;
weekly loss limits;
maximum simultaneous risk;
correlation between simultaneous signals;
overnight exposure if any;
gap risk;
execution risk.
Do not optimize risk management to rescue a bad strategy.
Risk management is allowed to improve implementation of a valid edge.
It must not manufacture an edge from noise.

23. SCALING MUST BE INVESTIGATED CAREFULLY
If a strategy has a genuine positive expectancy, investigate whether returns can be increased through:
multiple contracts;
risk-based sizing;
volatility scaling;
signal-strength sizing;
multiple independent setups;
multiple trades when signals are independent;
partial exits;
pyramiding only if explicitly justified;
portfolio-style combination of low-correlation MNQ edges.
But:
Never use martingale sizing.
Never increase risk simply because the previous trade lost.
Never average down to hide a poor entry.
Never increase size merely because the backtest looks temporarily favorable.
Scaling must be tied to:
independently validated edge strength;
liquidity;
drawdown tolerance;
risk limits;
execution feasibility.

24. CAPITAL MUST NOT CONTAMINATE DISCOVERY
During discovery:
Think in normalized units.
Do not reject an economically meaningful edge simply because current capital is small.
First determine:
Does the edge exist?
Then:
Can it be traded?
Then:
What capital is required?
Then:
How should risk scale?
Capital constraints are deployment constraints, not necessarily discovery constraints.

25. BUT DEPLOYMENT MUST BE CAPITAL-REALISTIC
After validation, calculate:
minimum practical account size;
margin;
tick value;
expected transaction costs;
slippage;
maximum contract count;
risk per trade;
daily risk;
drawdown;
realistic monthly distribution;
worst historical drawdown;
expected losing streak;
probability of ruin under reasonable assumptions.
Do not present theoretical compounding as guaranteed income.

26. MONTHLY CONSISTENCY IS A METRIC, NOT AN EXISTENCE GATE
Track:
profitable months;
losing months;
zero months;
annual return;
annual drawdown;
worst month;
best month;
consecutive losing months;
recovery time.
But do not reject a genuine edge merely because every calendar month is not positive.
Instead distinguish:
statistically valid but uneven
from:
statistically invalid.

27. YEAR-BY-YEAR ANALYSIS MUST REMAIN
For serious candidates report:
every year;
every relevant regime;
number of trades;
gross P&L;
net P&L;
expectancy;
win rate;
MAE;
MFE;
drawdown;
costs;
worst losing streak.
Do not hide bad years inside aggregate averages.

28. REGIME STABILITY MUST BE EXPLICIT
Test candidates across meaningful regimes.
Examples:
low volatility;
high volatility;
trending;
mean-reverting;
crisis/stress;
post-crisis;
different monetary regimes;
different liquidity regimes;
different market structures.
Do not automatically require identical performance in every regime.
Instead determine:
What conditions does the edge require?
A conditional edge can be legitimate.

29. ROBUSTNESS MUST TEST THE IDEA, NOT JUST ONE PARAMETER
For every candidate:
nearby thresholds;
nearby time windows;
alternative reasonable definitions;
slightly different entry timing;
slightly different exits;
cost assumptions;
slippage assumptions;
data-source changes where possible;
subperiods;
regimes.
The goal is not:
"Does the exact number 17.3 work?"
The goal is:
"Does the underlying phenomenon remain when reasonable implementation choices change?"

30. DO NOT OVER-OPTIMIZE THE STOP
This is especially important for our scalp objective.
If the strategy only works with:
exactly 2.1 points
but fails at:
2.0 or 2.2,
treat that as suspicious.
Investigate the natural adverse-excursion distribution.
The stop should arise from:
market structure;
volatility;
MAE;
mechanism;
rather than simply being the parameter that maximizes historical profit.

31. DISTINGUISH EDGE FROM EXECUTION
An edge can exist even if a particular execution implementation is poor.
Separate:
Phenomenon
Does price behave differently?
Strategy
Can we define a repeatable rule?
Execution
Can we actually enter/exit?
Economics
Does it remain profitable after costs?
Deployment
Can it be sized realistically?
This prevents us from throwing away a real phenomenon because our first execution model was bad.

32. BUILD A RESEARCH TREE, NOT A LINEAR CHECKLIST
The new framework should not force every research idea through exactly the same sequence.
Instead:
Branch A — Price/market structure
Branch B — Order flow
Branch C — Options
Branch D — Volatility
Branch E — Cross-market
Branch F — Macro
Branch G — News/events
Branch H — Positioning
Branch I — Liquidity
Branch J — Market internals
Branch K — State/regime
Branch L — Hybrid information
Each branch can generate candidates.
The confirmation system remains shared.

33. CREATE AN INFORMATION-LAYER PRIORITY SYSTEM
Do not prioritize a branch merely because it is easy to obtain.
Consider:
potential information value;
historical coverage;
point-in-time reliability;
uniqueness;
likely relationship to MNQ;
ability to produce intraday information;
execution feasibility;
research cost.
This should guide research allocation.

34. DO NOT SPEND INFINITE TIME ON OHLC
Historical OHLC research has already generated many nulls.
Therefore the new framework must explicitly recognize:
More OHLC transformations are not automatically more discovery.
OHLC remains important.
But once a family has been sufficiently explored and repeatedly produces nulls, research should shift toward richer information layers rather than endlessly inventing:
another candle pattern;
another moving average;
another breakout;
another arbitrary threshold.
The question should become:
What information is missing from ordinary OHLC?

35. DATA QUALITY IS A FIRST-CLASS RESEARCH OBJECT
Before trusting any dataset, verify:
timestamps;
timezone;
trading session;
missing observations;
duplicate records;
bad ticks;
contract rolls;
symbol changes;
settlement treatment;
historical revisions;
survivorship;
corporate actions where relevant;
vendor differences;
timestamp precision;
publication timing;
data latency.
Create a data-quality report before serious research.

36. POINT-IN-TIME IS REQUIRED AT MULTIPLE LEVELS
Do not limit "no lookahead" to feature formulas.
We need to prevent:
Feature-level leakage
Using future prices or future observations.
Dataset-level leakage
Using a dataset that was constructed using future information.
Revision leakage
Using revised historical information unavailable at the time.
Selection leakage
Inspecting validation results and then choosing the candidate.
Research-process leakage
Repeatedly using the supposed validation period to guide discovery.
Execution leakage
Assuming fills that could not realistically have occurred.
All six must be controlled.

37. VALIDATION MUST BE TRULY SEALED
The final RESEARCH_RULES.md should define:
Discovery period
Fully available for exploration.
Candidate freeze
Exact rule/features/parameters recorded.
Validation period
Not used to select or modify the candidate.
Replication period
A separate forward/era check where possible.
If the validation period has already been inspected repeatedly:
do not call it untouched validation.
Find or construct a genuinely independent confirmation set.

38. CANDIDATE FREEZE MUST BE COMPLETE
When freezing a candidate, record:
exact feature definitions;
exact timestamps;
exact entry condition;
exact direction;
exact horizon;
exact stop;
exact exit;
exact filters;
exact costs;
exact sizing assumption;
exact data version;
exact code version;
exact date range.
After freeze:
no silent changes.
If the rule changes:
it is a new candidate.

39. ALL RESEARCH MUST BE REPRODUCIBLE
Every serious result should have:
unique candidate ID;
hypothesis ID;
data version;
code version;
feature version;
test timestamp;
sample period;
development/validation designation;
result;
classification;
reason for promotion/rejection;
notes on modifications.
Never rely on memory.

40. MAINTAIN A NULL LEDGER
Null results are valuable.
Track:
hypothesis;
dataset;
period;
test;
result;
why rejected;
whether family is exhausted;
whether another information layer could revive it.
Do not repeatedly rediscover the same null.

41. MAINTAIN AN ARTIFACT LEDGER
Separate:
genuine null;
data artifact;
lookahead;
timestamp error;
bad execution assumption;
insufficient data;
impossible historical availability;
revision leakage.
An artifact is not the same thing as a failed hypothesis.

42. MAINTAIN A PROMISING/UNRESOLVED LEDGER
A candidate may be:
interesting;
underpowered;
mechanism unresolved;
data-limited;
validation pending.
Do not throw these into NULL prematurely.
Use a state such as:
PROMISING / UNRESOLVED
with a clear reason.

43. DISCOVERY SHOULD USE MULTIPLE TYPES OF EVIDENCE
For a candidate, consider:
Statistical evidence
Does the relationship persist?
Economic evidence
Is the magnitude meaningful?
Path evidence
What does MAE/MFE show?
Temporal evidence
Does the timing make sense?
Cross-regime evidence
Does it survive different states?
Mechanistic evidence
Is there a plausible explanation?
Execution evidence
Can it actually be traded?
Data evidence
Is the information genuinely available?
No single category should automatically replace the others.

44. DO NOT LET P-VALUES DOMINATE THE ENTIRE PROGRAM
P-values are useful.
They are not the definition of an economically useful trading edge.
Always consider:
effect size;
confidence interval;
sample size;
base rate;
distribution;
economic value;
costs;
MAE/MFE;
robustness.
A small p-value with negligible economic value is not automatically useful.
A large effect with tiny sample size is not automatically trustworthy.

45. RARE EVENTS REQUIRE SPECIAL HANDLING
If an event has only a small number of observations:
Do not immediately classify it as false.
Instead evaluate:
statistical power;
confidence interval;
effect magnitude;
prior plausibility;
replication requirements;
independent evidence.
A rare but potentially large edge should be marked:
underpowered / promising
rather than automatically:
NULL.
But it must not be deployed without sufficient confirmation.

46. THE FRAMEWORK MUST BE ABLE TO SAY "WE DON'T KNOW"
Allowed classifications should include:
SUPPORTED;
ROBUST;
TRADABLE;
PROMISING;
EXPLORATORY;
MECHANISM UNRESOLVED;
UNDERPOWERED;
MARGINAL;
NULL;
REJECTED;
BLOCKED;
ARTIFACT;
DATA-LIMITED;
EXECUTION-LIMITED;
OBJECTIVE-INCOMPATIBLE.
This is much better than forcing every result into yes/no.

47. DEFINE "OBJECTIVE-INCOMPATIBLE"
Use this when:
a phenomenon appears genuine but does not satisfy the current deployment objective.
Examples:
edge is too slow;
edge requires too much capital;
edge requires unavailable data;
edge has excessive MAE;
edge is overnight while our objective is intraday;
edge cannot be executed with our target account size.
This should not be reported as:
"No edge."

48. DEFINE THE FINAL RESEARCH OBJECTIVE CAREFULLY
We are not merely looking for:
maximum historical backtest profit.
We are looking for:
a causal or empirically robust, point-in-time observable, repeatable, economically meaningful MNQ phenomenon that can potentially be converted into a realistic intraday trading strategy.
That is the real target.

49. STRATEGY ENGINEERING MUST SEARCH FOR THE BEST USE OF A VALID PHENOMENON
Once a phenomenon survives confirmation, ask:
What is the earliest useful entry?
What is the natural stop?
How quickly does MFE occur?
Is the first reaction tradable?
Does waiting improve or worsen expectancy?
Can partial exits improve the distribution?
Is there a better exit based on time?
Is there a better exit based on state?
Does volatility-adjusted sizing help?
Does signal-strength sizing help?
Can multiple independent occurrences be traded?
Can two validated MNQ edges be combined?
Do not assume the first strategy representation is the best one.

50. RISK OF RUIN MUST BE EXPLICIT
For every deployable strategy estimate:
starting capital;
risk per trade;
maximum daily risk;
maximum weekly risk;
maximum open risk;
expected losing streak;
historical worst losing streak;
drawdown;
recovery time;
contract scaling;
margin requirements.
Never present a strategy as safe simply because its historical drawdown was small.

51. PROFIT MAXIMIZATION MUST NEVER OVERRIDE RISK CONTROL
The goal is:
maximize sustainable risk-adjusted economic value
not:
maximize raw backtest P&L.
If scaling increases:
tail risk;
slippage;
market impact;
drawdown;
execution uncertainty;
the framework must show that explicitly.

52. DO NOT ASSUME ONE STRATEGY MUST DO EVERYTHING
If multiple independent MNQ edges are found, investigate whether they can be combined.
Potential benefits:
smoother equity curve;
reduced drawdown;
better capital efficiency;
more trading opportunities;
improved monthly distribution.
But correlation must be measured.
Do not assume that two strategies are independent because their names differ.

53. CORRELATION MUST BE TESTED AT THE TRADE/EQUITY LEVEL
Investigate:
signal overlap;
P&L correlation;
drawdown overlap;
regime overlap;
loss clustering.
Two apparently different strategies may both fail during the same market condition.

54. DO NOT FORCE MONTHLY PROFITABILITY
The objective is not:
every month must be positive.
The objective is:
positive expected value with controlled downside and acceptable distribution.
Monthly results should be reported honestly.

55. THE FRAMEWORK MUST BE EASY FOR AN AI TO FOLLOW
This is a major reason for rebuilding the file.
The current document has accumulated many revisions.
The new RESEARCH_RULES.md must eliminate:
contradictory rules;
duplicated rules;
obsolete rules;
historical owner instructions;
conflicting sequencing;
ambiguous definitions.
Do not simply append another 20 sections to the old file.
Rewrite it cleanly.
The final file should contain one authoritative rule for each issue.
If a newer principle supersedes an older one:
remove or rewrite the older rule.
Do not leave both active.

56. CREATE A CLEAR HIERARCHY OF AUTHORITY
The new file should make clear:
Tier 1 — Non-negotiable integrity
no lookahead;
point-in-time;
data quality;
no leakage;
no cheating;
reproducibility.
Tier 2 — Discovery principles
broad discovery;
theory-guided research;
anomaly discovery;
information-layer exploration;
natural horizons.
Tier 3 — Confirmation
freeze;
sealed validation;
independent replication;
statistical/economic evaluation.
Tier 4 — Strategy engineering
entry;
stop;
exit;
execution;
sizing.
Tier 5 — Deployment
capital;
risk;
scaling;
monitoring.
This hierarchy should resolve conflicts.

57. WHEN RULES CONFLICT, INTEGRITY WINS
For example:
If broad discovery conflicts with point-in-time integrity:
point-in-time integrity wins.
If maximizing profit conflicts with realistic execution:
realistic execution wins.
If a promising result conflicts with an untouched validation requirement:
untouched validation wins.
If a mechanism is unknown but the data looks interesting:
discovery is allowed, but confirmation requirements become stricter.

58. DO NOT OPTIMIZE THE FRAMEWORK FOR OUR DESIRED ANSWER
This must be explicit.
We are allowed to discover:
no useful MNQ scalp edge exists.
We are also allowed to discover:
MNQ contains a large edge.
Both outcomes are acceptable.
The framework must not:
relax standards because results are negative;
tighten standards because results are positive;
move validation periods;
alter definitions after seeing results;
selectively report favorable periods.

59. BUT DO NOT OPTIMIZE THE FRAMEWORK FOR FINDING NOTHING EITHER
This is equally important.
Avoid a framework where:
every candidate must satisfy ten conditions before it is allowed to remain interesting.
The discovery process should be capable of saying:
"This is weird. We don't understand it yet. Investigate it."
That is not scientific weakness.
That is discovery.
The rigor comes later through confirmation.

60. RESEARCH SHOULD FOLLOW INFORMATION VALUE
At every stage ask:
What experiment would most reduce our uncertainty about whether a real MNQ edge exists?
Do not simply run the next item on a checklist.
If five years of OHLC testing are null, the answer is not necessarily:
run 500 more OHLC tests.
It may be:
obtain richer information.

61. BUILD A "WHAT ARE WE MISSING?" REVIEW
At regular research milestones, explicitly ask:
What information can MNQ respond to that we have not measured?
What participant behavior are we not observing?
What data is unavailable historically?
What information exists but is not point-in-time reconstructed?
What time horizon have we ignored?
What interactions have we not investigated?
What market states have we not conditioned on?
What execution information is missing?
What previous validated edge depended on information unavailable in the current framework?
What assumption in our framework could itself be suppressing discovery?
This review is mandatory.

62. HISTORICAL VALIDATED EDGES MUST INFORM RESEARCH PRIORITIES
If previous research showed stronger MNQ behavior from richer information such as:
order flow;
options;
volatility surface;
positioning;
do not treat those findings as historical trivia.
Use them to prioritize the next research branches.
However:
Do not assume previous success means the same mechanism will work again.
It is a research clue, not confirmation.

63. FREE DATA VS HIGH-VALUE DATA
Do not choose data purely because it is free.
A free low-information dataset may be less valuable than a difficult but high-information dataset.
For every candidate data source evaluate:
cost;
historical depth;
point-in-time integrity;
resolution;
completeness;
uniqueness;
reliability;
ability to support the target hypothesis.
If free data is sufficient:
use it.
If free data is structurally incapable of answering the question:
document the limitation rather than pretending it can.

64. DATA ACQUISITION MUST BE DESIGNED AROUND THE RESEARCH QUESTION
Before downloading a dataset ask:
What information does this dataset contain that the current research does not?
If the answer is:
none,
do not collect it merely because it is available.

65. NEWS/CALENDAR/COT DATA MUST HAVE POINT-IN-TIME TESTS
Create automated tests wherever possible.
Examples:
News
Verify no news item becomes available before its publication timestamp.
Economic data
Verify revisions do not contaminate the original observation.
COT
Verify report publication time is respected.
Options
Verify open-interest information is only used after publication/availability.
Cross-market
Verify timestamps are synchronized correctly.

66. TIMEZONE DISCIPLINE
Everything must use a canonical timezone internally.
Clearly document:
UTC;
CME exchange time;
New York time;
local time if relevant.
Never compare timestamps from different sources without normalization.

67. SESSION DEFINITIONS MUST BE EXPLICIT
For MNQ distinguish where relevant:
overnight;
premarket;
RTH;
opening period;
midday;
close;
settlement.
Do not assume a "day" means the same thing across datasets.

68. EXECUTION MODEL MUST MATCH THE INSTRUMENT
MNQ:
tick size;
tick value;
contract multiplier;
realistic commissions;
realistic spread;
realistic slippage;
market-order assumptions;
limit-order assumptions;
fill probability.
All must be explicitly documented.

69. DO NOT ASSUME HISTORICAL LIMIT FILLS
A backtest should not assume:
"price touched my limit, therefore I was filled"
unless the fill model supports that assumption.
Where queue information is unavailable:
use conservative assumptions.

70. DO NOT USE PERFECT EXITS
Avoid:
exact high exits;
exact low exits;
future-known reversal points;
hindsight-selected targets.
All exits must be definable from information available at the exit decision time.

71. SIGNAL TIMESTAMP MUST BE PRECISE
For every strategy define:
when signal becomes known;
when order can be sent;
assumed latency;
assumed fill;
when stop becomes active;
when exit decision occurs.
This is particularly important for fast MNQ strategies.

72. FAST STRATEGIES REQUIRE HIGHER EXECUTION BURDEN
The shorter the horizon:
the more execution assumptions matter.
Therefore a 30-second scalp must face stricter execution realism than a two-hour strategy.
Do not compare them solely by gross backtest points.

73. DISCOVERY SHOULD NOT ASSUME THAT SCALPING IS THE ONLY VALID FORM
Our objective is intraday trading.
That means:
overnight holding is not automatically the target.
But a longer-horizon phenomenon can still be valuable as a source of intraday information.
For example:
overnight condition → RTH response
may be converted into an intraday setup.
Therefore research longer-horizon relationships even when final deployment is intraday.

74. RESEARCH SHOULD ASK WHETHER A LONGER-HORIZON EFFECT CAN BE HARVESTED INTRADAY
For any valid longer-horizon phenomenon:
Investigate:
earliest point where the edge becomes visible;
intraday reaction;
conditional MFE;
time to realization;
whether entry can occur during RTH;
whether the overnight component can serve as state information.
This prevents us from throwing away useful information simply because the full phenomenon lasts longer than our intended holding period.

75. FINAL OUTPUT OF THE REBUILT RESEARCH_RULES.md
The new file should be substantially cleaner than the old file.
It should include, at minimum:
Mission
Research objective
Scope
Non-negotiable integrity rules
Point-in-time framework
Data architecture
Information-layer inventory
Discovery framework
Structured anomaly discovery
Candidate selection
Candidate freeze
Sealed validation
Statistical framework
Economic framework
MAE/MFE framework
Mechanism investigation
Falsification
Robustness
Execution modeling
Strategy engineering
Risk management
Scaling
Portfolio/edge combination
Capital realism
Research ledgers
Artifact handling
Null handling
Reproducibility
Research prioritization
Progress-review framework
Final deployment criteria
Reporting standards
Explicit definitions
Decision tree
AI operating instructions

76. THE AI OPERATING INSTRUCTIONS MUST BE EXPLICIT
The AI assistant must be instructed:
Never:
invent data;
invent results;
invent historical availability;
use future information;
silently revise hypotheses;
hide failed tests;
treat exploratory results as confirmatory;
call inspected validation "untouched";
optimize after seeing validation;
assume a mechanism because it sounds plausible;
assume correlation is causation;
assume a positive backtest is tradable;
use hindsight fills;
use revised historical data unknowingly;
use future membership/composition information;
silently change definitions.
Always:
state assumptions;
identify data limitations;
distinguish discovery from confirmation;
log candidate changes;
preserve point-in-time availability;
report negative results;
investigate anomalies;
test natural horizons;
test economic significance;
test execution;
test robustness;
protect validation;
preserve reproducibility.

77. THE ASSISTANT MUST NOT JUST WRITE THE NEW FILE — IT MUST AUDIT THE OLD ONE
Before producing the final RESEARCH_RULES.md:
Read the existing file completely.
Extract every important rule.
Identify duplicates.
Identify contradictions.
Identify obsolete instructions.
Identify rules that are too restrictive.
Identify rules that protect integrity and must remain.
Identify missing research dimensions.
Map every old rule into:
KEEP;
MODIFY;
REMOVE;
REPLACE;
ADD.
Then construct the new file.
Do not silently discard an old rule.
Every important change should have a reason.

78. CREATE A "LOST PRINCIPLES" CHECK BEFORE FINALIZING
Before declaring the new RESEARCH_RULES.md complete, compare it against the old framework and verify that none of the following have disappeared:
no lookahead;
point-in-time data;
development/validation separation;
cost realism;
MAE/MFE;
robustness;
reproducibility;
null ledger;
artifact ledger;
candidate freeze;
execution realism;
risk controls;
no martingale;
no revenge sizing;
no cherry-picking;
year-by-year analysis;
regime analysis;
monthly distribution tracking;
capital-neutral discovery;
MNQ specialization;
richer information sources;
MBO;
options;
volatility;
market internals;
cross-market research;
event research;
macro information;
news;
COT/positioning;
data-quality discipline.
If anything important is lost, restore it.

79. DO NOT SIMPLY MAKE THE DOCUMENT LONGER
The objective is not:
old RESEARCH_RULES.md + 50 more pages.
The objective is:
one coherent operating system.
Remove repetition.
Merge related principles.
Define terms once.
Use tables where helpful.
Use decision trees where helpful.
Use explicit precedence rules.
Make the final document easy for an AI to execute.

80. THE FINAL STANDARD
The rebuilt framework should allow us to say:
"We searched broadly enough that a genuinely observable MNQ edge had a fair opportunity to be discovered."
AND simultaneously:
"When we claim an edge exists, we have protected ourselves against lookahead, selection bias, overfitting, data revisions, execution fantasy, and confirmation leakage."
That is the target.

81. MOST IMPORTANT PRINCIPLE
Do not accidentally create a framework where:
the absence of a discoverable edge is caused by the framework itself.
At the same time, do not create a framework where:
the existence of an apparent edge is caused by the framework itself.
The research architecture must protect against both failure modes.

82. FINAL QUESTION THE NEW FRAMEWORK MUST ANSWER
At the end of the research process, we want to be able to distinguish among:
A. "No MNQ edge exists."
B. "MNQ contains effects, but none fit our intraday objective."
C. "MNQ contains a robust intraday phenomenon, but we cannot execute it profitably."
D. "MNQ contains a robust tradable intraday edge."
E. "MNQ contains multiple sufficiently independent edges that can potentially be combined."
These are scientifically different conclusions.
Never collapse them into a single:
"strategy found / strategy not found."

83. WHAT I WANT YOU TO PRODUCE NOW
Using the existing RESEARCH_RULES.md and all the principles above:
Step 1 Perform a complete audit of the existing framework.
Step 2 Create a KEEP / MODIFY / REMOVE / REPLACE / ADD map.
Step 3 Identify every contradiction or instruction collision.
Step 4 Identify every discovery restriction that could cause us to miss a real MNQ edge.
Step 5 Identify every integrity rule that must remain untouched.
Step 6 Design the new research architecture.
Step 7 Rewrite the entire RESEARCH_RULES.md from scratch as a clean authoritative document. Do NOT merely patch the old file.
Step 8 Make the new file internally consistent.
Step 9 Make it operational for an AI researcher.
Step 10 Perform a final "nothing lost" audit against the old framework.
Step 11 Perform a second audit specifically asking: "Could this new framework still accidentally suppress discovery of a genuinely novel MNQ edge?" If yes, fix it.
Step 12 Perform a third audit asking: "Could this new framework allow us to fool ourselves into believing an edge exists?" If yes, fix it.

84. THE FINAL PHILOSOPHY
We are not trying to make the research:
easier.
We are trying to make it:
broader during discovery and harder during confirmation.
That is the central design principle.
Discovery should be expansive.
Confirmation should be ruthless.
Strategy engineering should be realistic.
Risk management should be conservative.
Deployment should be evidence-driven.
And throughout the entire program:
Never manufacture an edge.
But equally:
Never prevent ourselves from discovering an edge merely because we did not know what it would look like beforehand.
