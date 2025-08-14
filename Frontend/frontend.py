from flask import request,Flask,render_template,jsonify,abort,redirect,url_for,make_response
import requests
from time import sleep
import json
app = Flask(__name__)

@app.route("/")
def ADDProfile():
  return render_template("index.html",post={'error':''})



@app.route("/<typel>/afterlogin", methods=['POST'])
def aferLogin(typel):
	if not request.json:
        	abort(400)
	userid = request.json['userid']
	password = request.json['password']
	usertype = typel
	dataj = {'userid': userid,'password':password,"usertype":usertype}
	out = requests.post("http://localhost:3000/afterlogin",json=dataj)
	#out = json.loads(out.text) 
	print(out.text)
	try:
		
		if(json.loads(out.text)['errorcode'] == 402):
			return abort(400)
	except:
		if(out.text =="admin"):
			pass
		elif(out.text == "Faculty"):
			return redirect('http://localhost:8000/Faculty/'+userid,302)
		elif(out.text == "Student"):
			return redirect('/Student/'+userid)


@app.route("/login")
def Login():
	return render_template("login.html")




@app.route("/api/register-user/",methods=['POST'])
def api_register_user():
	if not request.json:
		abort(400)
	userid = request.json['userid']
	password = request.json['password']
	usertype = request.json['usertype']
	dataj = {'userid': userid,'password':password,"usertype":usertype}
	out = requests.post("http://localhost:3000/api/register-user/",json=dataj)
	sleep(3)
	if("Type" in out.text):
			return abort(400)
	return redirect('/login')

@app.route("/<typel>/<name>/<rollno>/GetStudentInfo")
def GetStudentInfo(name,typel,rollno):
	if(typel != "Faculty" and typel != "Student"):
		return "error"
	else:
   		return render_template("Student.html", out=  api_GetStudentInfo(name,typel,rollno))

@app.route("/<typel>/api/AdmitAStudent/",methods=['POST'])
def api_AdmitAStudent(typel):
	if(typel != "admin"):
		abort(403)
	if not request.json:
		abort(400)
	userid = request.json['username']
	rollno = request.json['rollno']
	name = request.json['name']
	dataj = {'username': userid,'rollno':rollno,"name":name,'usertype':typel}
	out = requests.post("http://localhost:3000/api/AdmitAStudent/",json=dataj)
	if(json.loads(out.text)['errorCode'] == 404):
		return redirect('/admin/'+userid+'/Aerror')
	else:
		return redirect('/admin/'+userid+'/Asuccess')


@app.route("/<typel>/api/AddGrade/",methods=['POST'])
def api_AddGrade(typel):
	if(typel != "Faculty"):
		abort(403)
	if not request.json:
		abort(400)
	userid = request.json['username']
	semno = request.json['semno']
	rollno = request.json['rollno']
	Dict = request.json['dict']
	dataj = {'username': userid,'semno':semno,'usertype':typel,'dict':Dict,'rollno':rollno}
	out = requests.post("http://localhost:3000/api/AddGrade/",json=dataj)
	sleep(3)
	out = json.loads(out.text)
	if(out['errorCode'] == 404):
		return redirect('/Faculty/'+userid+'/Aerror')
	else:
		return redirect('/Faculty/'+userid+'/Asuccess')

def api_GetStudentInfo(name,typel,rollno):
	userid = name
	dataj = {'username': userid,"usertype":typel,'rollno':rollno}
	out = requests.get("http://localhost:3000/api/GetStudentInfo",params=dataj)
	print(out.url)
	sleep(3)
	out = json.loads(out.text)
	return out

	

@app.route("/admin/")
def admin():
	return render_template("Admin.html")



@app.route("/admin/<name>/Asuccess")
def Faculty_success(name):
	return render_template("Admin.html",post={'error':'Student Admitted'})

@app.route("/admin/<name>/Aerror")
def Faculty_error(name):
	return render_template("Admin.html",post={'error':'Something went wrong try again'}),201

@app.route("/Student/<name>")
def Student(name):
    return render_template("Student.html")

@app.route("/Faculty/<name>/")
def Faculty(name):
        return render_template("Faculty.html")

@app.route("/Admin/<name>/")
def Admin_dash(name):
        return render_template("Admin.html")

@app.route("/register-user/error")
def login_err():
	return render_template("index.html",post={"error":"Something went wrong please retry."})

@app.route("/register-user/success")
def login_suc():
	return render_template("index.html",post={"error":"Please wait 24 hours till admin of the group enrolls you..."})

@app.route("/register-user/login")
def login_log():
	return redirect(url_for('Login'))



if __name__ == "__main__":
	app.jinja_env.auto_reload = True
	app.config['TEMPLATES_AUTO_RELOAD'] = True
	app.run(host='127.0.0.1', port=8000, debug=True)
