FROM python
EXPOSE 5000
WORKDIR /myapp
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
CMD ["python","main.py"]
