FROM alpine:3.20

RUN apk add --no-cache bind bind-tools

COPY named.conf /etc/bind/named.conf
COPY zones /etc/bind/zones

RUN mkdir -p /var/cache/bind /var/run/named \
    && sed -i 's/\r$//' /etc/bind/named.conf /etc/bind/zones/* \
    && chown -R named:named /etc/bind /var/cache/bind /var/run/named

EXPOSE 53/tcp 53/udp

USER named

CMD ["named", "-g", "-c", "/etc/bind/named.conf", "-u", "named"]
