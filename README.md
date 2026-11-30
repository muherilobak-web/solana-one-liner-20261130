[![make.fun](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![Rank](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/muherilobak-web/solana-one-liner-20261130/rank.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![Reward](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/muherilobak-web/solana-one-liner-20261130/reward.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)

# The Solana One-Liner Open

## Concept

The pitch takes one everyday act everyone recognises — splitting a lunch bill with a friend — and shows it landing on Solana before the waiter even comes back, for less than a penny: the speed and the near-zero cost are the surprise, not a slogan about the network.

## Run

```sh
python3 main.py
```

This writes the one-line entry to `entry.txt` inside the directory given by `MAKEFUN_OUTPUT_DIR` (default `/output`), creating the directory if needed. To check locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/solana-one-liner-out python3 main.py
cat /tmp/solana-one-liner-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
