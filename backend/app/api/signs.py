from fastapi import APIRouter, Depends, HTTPException, Query, status
from app.schemas.sign import SignCreate, SignResponse, SignUpdate
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.dependencies import get_db
from app.models import Sign
from app.schemas.sign import SignCreate, SignResponse


router = APIRouter(
    prefix="/signs",
    tags=["Signs"],
)


@router.post(
    "",
    response_model=SignResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_sign(
    sign_data: SignCreate,
    db: Session = Depends(get_db),
):
    sign = Sign(**sign_data.model_dump())

    db.add(sign)
    db.commit()
    db.refresh(sign)

    return sign


@router.get("", response_model=list[SignResponse])
def get_signs(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=50, ge=1, le=100),
    db: Session = Depends(get_db),
):
    statement = (
        select(Sign)
        .order_by(Sign.id)
        .offset(skip)
        .limit(limit)
    )

    return db.scalars(statement).all()


@router.get("/{sign_id}", response_model=SignResponse)
def get_sign(
    sign_id: int,
    db: Session = Depends(get_db),
):
    sign = db.get(Sign, sign_id)

    if sign is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sign not found",
        )

    return sign

@router.patch("/{sign_id}", response_model=SignResponse)
def update_sign(
    sign_id: int,
    sign_data: SignUpdate,
    db: Session = Depends(get_db),
):
    sign = db.get(Sign, sign_id)

    if sign is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sign not found",
        )

    update_data = sign_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(sign, field, value)

    db.commit()
    db.refresh(sign)

    return sign


@router.delete("/{sign_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_sign(
    sign_id: int,
    db: Session = Depends(get_db),
):
    sign = db.get(Sign, sign_id)

    if sign is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sign not found",
        )

    db.delete(sign)
    db.commit()

    return None