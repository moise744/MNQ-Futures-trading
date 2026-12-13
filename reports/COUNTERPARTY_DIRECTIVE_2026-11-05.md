# Owner directive, 2026-11-05: "Think like the other side of the trade" (verbatim; image links omitted, the message was sent twice and is saved once)

We've spent considerable time researching MNQ, testing hypotheses, investigating patterns, evaluating strategies, and even moving toward machine learning. But there's another question we should consistently ask:

Who is on the other side of our trade, why are they taking that trade, and what makes them lose money while we make money?

Let's examine this carefully.

## 1. First, understand the game we're playing

MNQ is a futures market. Every contract has a buyer and a seller.

Imagine:

- You buy MNQ at 25,000.
- Someone else sells MNQ at 25,000.
- MNQ rises to 25,020.
- You close your position and make $40 (2 MNQ points × $2 per point).
- The other side loses $40 if they held the matching position until your exit.

That's the basic idea.

One trade, two opposing positions — You: BUY +$40; price rises 20 points; Counterparty: SELL −$40; before fees and costs. Simplified example of matched positions held over the same price movement.

This is why futures are approximately a zero-sum game before transaction costs.

After commissions, exchange fees and slippage, the combined result for traders is negative.

But there's an important correction: not every institutional participant is trying to take money from retail traders. Some are hedging, some are providing liquidity, some are speculating, and some are executing large portfolios.

Nevertheless, we must understand their incentives.

## 2. The participants we're competing against

Institutional traders and hedge funds — They may have sophisticated models, substantial capital, research teams and execution systems. They can identify opportunities and manage large positions.

Market makers — They provide liquidity by quoting buy and sell prices. They manage inventory and attempt to earn from spreads and other strategies.

Retail traders — They include beginners, experienced scalpers, systematic traders and discretionary traders. Their decisions and order placement contribute to market activity.

Hedgers — They may trade futures to reduce risk elsewhere. Their objective isn't necessarily to make money from the futures position itself.

The important point: we aren't simply competing against people who have more money. We're competing in an environment where participants have different information, objectives, time horizons and execution capabilities.

## 3. The perspective we've been missing

Consider a simple scenario.

MNQ approaches yesterday's high.

Many retail traders might think:

- If price breaks above yesterday's high, I'll buy.
- If price reaches yesterday's high, I'll sell.
- I'll put my stop just below the high.

But now think from the perspective of a large participant.

They might ask:

1. Where are the available buy orders?
2. Where are the stop-loss orders?
3. Where can I execute a large order without moving the market too much?
4. Are buyers actually willing to continue buying at higher prices?
5. If price breaks the high, will there be enough new buying to sustain the move?

This leads us to an important concept: liquidity.

For example, above a previous high, there may be stop orders from traders who are short. When triggered, those orders can become market buy orders.

That can create available buying liquidity.

A large seller might be able to sell into that buying interest.

But we must test whether this actually happens and under what conditions. We shouldn't automatically label every breakout a stop hunt.

## 4. How this changes our MNQ research

I want us to add a new research philosophy.

Previously, our main question was:

Can we discover a repeatable statistical pattern in MNQ?

Now we should ask four connected questions:

| Research question | What we're investigating |
| ----------------- | ------------------------ |
| Statistical | Does the pattern actually exist? |
| Economic | Why should the pattern exist? |
| Counterparty | Who might be taking the other side, and why? |
| Execution | Can we exploit the opportunity after realistic costs and fills? |

For example, our existing CAA1 strategy investigates previous RTH highs/lows, quiet overnight conditions, and whether price tests and holds those levels.

We shouldn't just ask whether CAA1 makes money.

We should investigate:

- Who is providing liquidity around those levels?
- What happens to aggressive buying and selling?
- Are traders trapped after failed breakouts?
- Does price movement reflect genuine demand or temporary order imbalance?
- Can we identify the difference using information actually available at the time?
- Does the effect survive different market regimes?

And we should apply this thinking to our future machine-learning research too.

We shouldn't just train a model to recognize profitable historical patterns. We should investigate whether those patterns reflect actual market mechanisms.

## 5. Our new research principle

I would make this a permanent principle for our MNQ research:

## Think like the other side of the trade.

Before entering a trade, investigate:

1. Who might be taking the opposite position?
2. What are their possible incentives?
3. Where might they need liquidity?
4. What would make them wrong?
5. What observable evidence would show that their position is becoming vulnerable?
6. Can we exploit that situation consistently, after costs?

Never assume the explanation is true just because the historical chart looks convincing. Test it.

One more important thing: we should not assume that every large participant knows what will happen next. Institutions compete against each other too. A hedge fund can lose to another hedge fund. A market maker can lose money managing inventory. There is no single coordinated opponent.

## My recommendation

I think this should become an additional layer in our existing research methodology, not a replacement for it.

We already have approximately 70 experiments behind us, a frozen CAA1 candidate, and plans to investigate machine learning. We shouldn't throw that work away.

Instead, we should become more sophisticated in how we formulate hypotheses.

Our goal isn't to predict where the market will go simply by looking at historical prices. Our goal is to understand the incentives, positioning, liquidity and behaviour that can cause prices to move, then find statistically demonstrable ways to benefit from those mechanisms.

And I want to preserve one distinction: we're not trying to outsmart every institutional trader. We're looking for small, repeatable situations where the actions or constraints of other market participants create an opportunity we can exploit.

That's a much stronger foundation for serious quantitative research.
