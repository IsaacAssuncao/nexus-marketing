FROM nginx:1.27-alpine

COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY html /usr/share/nginx/html

RUN sed -i 's/\r$//' /etc/nginx/conf.d/default.conf
