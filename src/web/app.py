from flask import *;
from CarWithEmergencyStop import Car  
app = Flask(__name__)

car = Car()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/speed", methods=['GET', 'POST'])
def speedController():
    if request.method == 'POST':
        # TODO: Control Lib Connection
        wheelSpeed = request.values
        print("speed POST backend successful" + str(request.get_data()))
        return make_response('index.html', 204)
    elif request.method == 'GET':
        # TODO: Control Lib Connection
        print("speed GET backend successful" + str(request.get_data()))
        return "2000" , 200
    else:
        return make_response('error.html', 403)

# called by moveForward, moveLeft, moveRight but only moves forward
@app.route("/api/drive", methods=['POST'])
def driveController():
    if request.method == 'POST':
        print("drive POST backend successful" + str(request.get_data()))
        car.setRunning(True)
        return make_response('index.html', 204)
    else:
        return make_response('error.html', 403)
    
@app.route("/api/stop", methods=['POST'])
def stopController():
    if request.method == 'POST':
        print("drive POST backend successful" + str(request.get_data()))
        car.setRunning(False)
        return make_response('index.html', 204)
    else:
        return make_response('error.html', 403)

@app.route("/api/rotate", methods=['POST'])
def rotateController():
    if request.method == 'POST':
        print("rotate POST backend successful" + str(request.get_data()))
        if (request.json["direction"] == 0): car.setRotating(0)
        elif (request.json["direction"] == -1): car.setRotating(-20)
        elif (request.json["direction"] == 1): car.setRotating(20)
        return make_response('index.html', 204)
    else:
        return make_response('error.html', 403)