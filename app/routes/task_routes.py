from flask import Blueprint, request, jsonify, render_template, redirect, url_for, flash
from flask_login import login_required, current_user

from app.extensions import db, socketio
from app.models.task import Task
from app.services.analytics_service import get_task_analytics

task_bp = Blueprint("task", __name__)


@task_bp.route("/")
@login_required
def dashboard():

    tasks = Task.query.filter_by(user_id=current_user.id).all()

    analytics = get_task_analytics(current_user.id)

    return render_template(
        "dashboard/index.html",
        tasks=tasks,
        analytics=analytics
    )


@task_bp.route("/add-task", methods=["POST"])
@login_required
def add_task():

    title = request.form.get("title")

    description = request.form.get("description")

    priority = request.form.get("priority")

    task = Task(
        title=title,
        description=description,
        priority=priority,
        status="Pending",
        user_id=current_user.id
    )

    db.session.add(task)

    db.session.commit()

    socketio.emit("task_update", {
        "message": "New task added"
    })

    flash("Task added successfully", "success")

    return redirect(url_for("task.dashboard"))


@task_bp.route("/delete-task/<int:task_id>")
@login_required
def delete_task(task_id):

    task = Task.query.get_or_404(task_id)

    if task.user_id != current_user.id:
        return "Unauthorized", 403

    db.session.delete(task)

    db.session.commit()

    socketio.emit("task_update", {
        "message": "Task deleted"
    })

    flash("Task deleted", "danger")

    return redirect(url_for("task.dashboard"))


@task_bp.route("/update-task/<int:task_id>", methods=["POST"])
@login_required
def update_task(task_id):

    task = Task.query.get_or_404(task_id)

    if task.user_id != current_user.id:
        return "Unauthorized", 403

    task.status = request.form.get("status")

    db.session.commit()

    socketio.emit("task_update", {
        "message": "Task updated"
    })

    flash("Task updated", "info")

    return redirect(url_for("task.dashboard"))


# REST API - GET ALL TASKS

@task_bp.route("/api/tasks", methods=["GET"])
@login_required
def get_tasks():

    tasks = Task.query.filter_by(user_id=current_user.id).all()

    data = []

    for task in tasks:

        data.append({
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "priority": task.priority,
            "status": task.status
        })

    return jsonify(data)


# REST API - ADD TASK

@task_bp.route("/api/tasks", methods=["POST"])
@login_required
def api_add_task():

    data = request.json

    task = Task(
        title=data["title"],
        description=data["description"],
        priority=data["priority"],
        status=data.get("status", "Pending"),
        user_id=current_user.id
    )

    db.session.add(task)

    db.session.commit()

    socketio.emit("task_update", {
        "message": "Task created via API"
    })

    return jsonify({
        "message": "Task created successfully"
    }), 201


# REST API - UPDATE TASK

@task_bp.route("/api/tasks/<int:task_id>", methods=["PUT"])
@login_required
def api_update_task(task_id):

    task = Task.query.get_or_404(task_id)

    if task.user_id != current_user.id:
        return jsonify({
            "error": "Unauthorized"
        }), 403

    data = request.json

    task.title = data.get("title", task.title)

    task.description = data.get("description", task.description)

    task.priority = data.get("priority", task.priority)

    task.status = data.get("status", task.status)

    db.session.commit()

    socketio.emit("task_update", {
        "message": "Task updated via API"
    })

    return jsonify({
        "message": "Task updated successfully"
    })


# REST API - DELETE TASK

@task_bp.route("/api/tasks/<int:task_id>", methods=["DELETE"])
@login_required
def api_delete_task(task_id):

    task = Task.query.get_or_404(task_id)

    if task.user_id != current_user.id:
        return jsonify({
            "error": "Unauthorized"
        }), 403

    db.session.delete(task)

    db.session.commit()

    socketio.emit("task_update", {
        "message": "Task deleted via API"
    })

    return jsonify({
        "message": "Task deleted successfully"
    })