from flask import Flask, render_template, redirect, url_for
import RPi.GPIO as GPIO

app = Flask(__name__)

# Set up GPIO
LED_PINS = {
    'led1': 17,
    'led2': 27,
    'led3': 22
}

GPIO.setmode(GPIO.BCM)
for pin in LED_PINS.values():
    GPIO.setup(pin, GPIO.OUT)

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/led/<led_id>/<action>')
def led(led_id, action):
    if led_id in LED_PINS:
        if action == 'on':
            GPIO.output(LED_PINS[led_id], GPIO.HIGH)
        elif action == 'off':
           GPIO.output(LED_PINS[led_id], GPIO.LOW)
    return redirect(url_for('index'))

@app.route('/shutdown')
def shutdown():
    GPIO.cleanup()
    return "Shutting down..."

if __name__ == '__main__':
    try:
        app.run(host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        GPIO.cleanup()