# Voice reception desk

Route a spoken or typed request and hold an available slot for this simulation. Optional browser dictation may use an online speech service.

![Dashboard with sample results](screenshot.png)

## Tools

Python 3.11+, Web Speech · Python, HTML, CSS and vanilla JavaScript. The included data is synthetic.


## Run locally

From this project directory with an activated virtual environment

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python app.py
```

Visit http://127.0.0.1:8000 and edit the JSON input. Select **Run analysis** to recompute the results, or **Reset** to restore the example. Download the result as JSON.

## Docker

```sh
docker build -t voice-frontdesk-lab .
docker run --rm -p 127.0.0.1:8000:8000 voice-frontdesk-lab
```

## Reproduce the experiment

The browser posts JSON to `/run`. The local HTTP handler delegates to `engine.run` and returns a summary, measurements and evidence. Each request runs independently. Use synthetic inputs only. This is a local prototype without authentication.

Try changing the sample as in the second unit test

```python
data['transcript']='Book 18:00'
```

The expected condition is `result['summary']=='Unavailable'`. Inspect the results alongside the implementation in [engine.py](engine.py).

## License

[MIT](LICENSE)
