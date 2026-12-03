
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models.contest import Contest
from app.models.registration import Registration, TeamMember
from app.models.user import User
from app.schemas.registration import RegistrationCreate


def register_for_contest(
    db: Session,
    contest_id: int,
    user_id: int,
    registration_data: RegistrationCreate
):
    contest = db.query(Contest).filter(
        Contest.id == contest_id,
        Contest.is_published == True
    ).first()

    if contest is None:
        return None, "Contest not found"

    now = datetime.now(timezone.utc)

    if now > contest.registration_deadline:
        return None, "Registration deadline has passed"

    if now >= contest.start_time:
        return None, "Contest has already started"

    existing_registration = db.query(Registration).filter(
        Registration.contest_id == contest_id,
        Registration.user_id == user_id
    ).first()

    if existing_registration:
        return None, "You are already registered for this contest"

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if user is None:
        return None, "User not found"

    members = registration_data.members

    if contest.format == "individual":

        if registration_data.team_name is not None:
            return None, "Individual contest does not require a team name"

        if members:
            return None, "Individual contest does not require team members"

    elif contest.format == "team":

        if not registration_data.team_name:
            return None, "Team name is required"

        total_members = len(members) + 1

        if not (
            contest.min_team_size
            <= total_members
            <= contest.max_team_size
        ):
            return None, "Team size is outside the allowed limit"

        member_emails = [
            member.email.lower()
            for member in members
        ]

        if user.email.lower() in member_emails:
            return None, "Team leader cannot be added again"

        if len(member_emails) != len(set(member_emails)):
            return None, "Duplicate member emails are not allowed"

    new_registration = Registration(
        contest_id=contest_id,
        user_id=user_id,
        team_name=registration_data.team_name
    )

    try:
        db.add(new_registration)
        db.flush()

        if contest.format == "team":

            leader = TeamMember(
                registration_id=new_registration.id,
                name=user.username,
                email=user.email
            )

            db.add(leader)

            for member in members:
                new_member = TeamMember(
                    registration_id=new_registration.id,
                    name=member.name,
                    email=member.email
                )

                db.add(new_member)

        db.commit()
        db.refresh(new_registration)

        return new_registration, None

    except Exception:
        db.rollback()
        raise
