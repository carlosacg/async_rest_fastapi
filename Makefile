run:
	uvicorn main:app --reload

lint-fix:
	@python -m black .
	@python -m isort --atomic . --profile black