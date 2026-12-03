FROM public.ecr.aws/lambda/python:3.13

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/

COPY pyproject.toml uv.lock ./

RUN uv pip install --system --no-cache -r <(uv export --locked --format requirements-txt --no-dev --no-emit-project)

COPY lambda_function.py model.bin ./

CMD ["lambda_function.lambda_handler"]