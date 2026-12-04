# EPP collaboration demo

A tiny repository used in the screencasts of
[Effective Programming Practices for Economists](https://effective-programming-practices.vercel.app/)
on pre-commit hooks and on collaboration via pull requests.

`clean_data.py` cleans the answers to a small course survey, `test_clean_data.py` tests
it. `main` is protected: every change goes in on a branch, via a pull request.

```bash
pixi run tests
prek install
```
