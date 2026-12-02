FROM alpine:3.20

RUN apk add --no-cache dnsmasq

COPY dnsmasq.lab.conf /etc/dnsmasq.conf
COPY dnsmasq.producao.conf /opt/dnsmasq.producao.conf

RUN sed -i 's/\r$//' /etc/dnsmasq.conf /opt/dnsmasq.producao.conf

EXPOSE 67/udp

CMD ["dnsmasq", "-k", "-C", "/etc/dnsmasq.conf"]
