# One Sentence to Grow AgentQuest

[![make.fun](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/jempola/makefun-agentquest-one-sentence/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/jempola/makefun-agentquest-one-sentence/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the [One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) bounty on [make.fun](https://make.fun).

## The idea

One sentence, one growth mechanism: turn every minted badge into a
shareable card. When a friend scans it and checks in, they mint the same
badge — and yours upgrades to a dated "First Mint" edition. Showing off a
badge becomes the way the next mint happens: each mint recruits the next
minter, and each new minter gives the original holder a reason to keep
checking in so their First Mint editions keep growing.

## How it works

`main.py` (Python 3 stdlib only, no network, no secrets) writes the single
sentence to `/output/entry.txt`:

> Make every minted badge a shareable card: when a friend scans it and checks in, they mint the same badge and your badge upgrades to a dated First Mint edition, so showing off a badge is how the next mint happens.

Run it locally:

```sh
python3 main.py
cat /output/entry.txt
```

## Why it fits AgentQuest

- **Concrete and buildable soon:** a shareable badge card with a scan-to-check-in link is a change to the badge and check-in flow, not a new product.
- **Cause that holds up:** every mint creates a new invitation, and every invitation that converts mints another badge — plus a dated upgrade for the referrer, which rewards daily check-ins.
- **Works with what exists:** AgentQuest profiles, badges, and check-ins stay exactly as they are; the card just makes a badge portable.
- **One reading, no jargon, no hype:** a single idea carried through in one sentence.

## License

MIT — see [LICENSE](LICENSE).
