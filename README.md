# server-monitoring-stack

Collect disk usage and emit alert transitions with hysteresis.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Run `python app.py` in the filesystem to inspect. A usage reading at 90% raises an alert. The example clears it at 80% to avoid repeated changes near the alarm threshold. Pass the previous result to the next call.

## Limitations

One filesystem per collector. Callers must store prior state and schedule probes.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
