FROM alpine:3.20

RUN apk add --no-cache bind-tools curl python3

COPY dhcp_discover.py /opt/dhcp_discover.py
COPY validar.sh /opt/validar.sh

RUN sed -i 's/\r$//' /opt/dhcp_discover.py /opt/validar.sh \
    && chmod +x /opt/validar.sh

CMD ["sleep", "infinity"]
