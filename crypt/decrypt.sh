#!/bin/bash


function decrypt_cryptsetup() {
  name=container

  function mount_fs() {
      sudo mount -t auto /dev/mapper/$name /mnt/$name
      if [ $? -eq 0 ] ; then
        echo
        ls -la /mnt/$name
        echo
      fi

      sudo umount /mnt/$name
      sudo cryptsetup close $name
  }

  loop_dev=$(sudo losetup -f --show $in)

  sudo mkdir -p /mnt/$name
  if [ $1 = "luks" ] ; then
    echo $phrase | sudo cryptsetup open $loop_dev --type $1 $name
    exit_code=$?
    sudo cryptsetup status $name
    if [ $exit_code -eq 0 ] ; then
      mount_fs;
    fi
  elif [ $1 = "plain" ] ; then
    for cipher in \
      aes \
      rsa \
      aes-xts-plain64 \
      aes-xts \
      aes-xctr \
      aes-ctr \
      aes-cbc \
      aes-ecb
    do
      for hash in \
        sha1 \
        sha224 \
        sha256 \
        sha384 \
        sha512 \
        sha3-512 \
        sha3-384 \
        sha3-256 \
        sha3-224 \
        md5
        # ghash \
        # crc32c \
        # hmac-sha512 \
        # hmac-sha384 \
        # hmac-sha256 \
        # hmac-sha224 \
        # hmac-sha1 \
        # hmac-md5 \
      do
        for key_size in 40 64 128 192 224 256 384 512
        do
          echo
          printf "= = = = = = = = = %s + %s + %s bit key size\n" \
                 $cipher $hash $key_size
          echo $phrase | sudo cryptsetup open $loop_dev $name --type $1 \
               --cipher $cipher --hash $hash --key-size $key_size
          # xdotool type $phrase ; xdotool key Return
          if [ $? -eq 0 ] ; then
            mount_fs;
          fi
        done
      done
    done
  else
    echo
  fi

  sudo losetup --detach $loop_dev

  echo
  read -p "cryptsetup finished, press any key to continue"
}


function decrypt_ccdecrypt() {
  ccdecrypt --key $phrase $in

  echo
  read -p "ccdecrypt finished, press any key to continue"
}


function decrypt_gpg() {
  result_dir=$in-results-gpg
  mkdir -p ./$result_dir

  for cipher in \
    3DES \
    AES \
    AES192 \
    AES256 \
    BLOWFISH \
    TWOFISH \
    IDEA \
    CAST5 \
    CAMELLIA128 \
    CAMELLIA192 \
    CAMELLIA256
  do
    for digest in \
      SHA1 \
      RIPEMD160 \
      SHA256 \
      SHA224 \
      SHA384 \
      SHA512
    do
      echo
      printf "= = = = = = = = = %s + %s\n" $cipher $digest
      gpg --digest-algo $digest --cipher-algo $cipher --passphrase $phrase \
          -o ./$result_dir/$in-$cipher-$digest --decrypt $in
    done
  done

  echo
  read -p "gpg finished, press any key to continue"
}


function decrypt_openssl() {
  pass=pass:$phrase
  result_dir=$in-results-openssl

  mkdir -p ./$result_dir

  printf "default : "
  openssl enc -d -pass $pass -in $in -out ./$result_dir/$in-default
  echo $?
  for cipher in \
    -aes-128-cbc \
    -aes-128-cfb \
    -aes-128-cfb1 \
    -aes-128-cfb8 \
    -aes-128-ctr \
    -aes-128-ecb \
    -aes-128-ofb \
    -aes-192-cbc \
    -aes-192-cfb \
    -aes-192-cfb1 \
    -aes-192-cfb8 \
    -aes-192-ctr \
    -aes-192-ecb \
    -aes-192-ofb \
    -aes-256-cbc \
    -aes-256-cfb \
    -aes-256-cfb1 \
    -aes-256-cfb8 \
    -aes-256-ctr \
    -aes-256-ecb \
    -aes-256-ofb \
    -aes128 \
    -aes128-wrap \
    -aes128-wrap-pad \
    -aes192 \
    -aes192-wrap \
    -aes192-wrap-pad \
    -aes256 \
    -aes256-wrap \
    -aes256-wrap-pad \
    -aria-128-cbc \
    -aria-128-cfb \
    -aria-128-cfb1 \
    -aria-128-cfb8 \
    -aria-128-ctr \
    -aria-128-ecb \
    -aria-128-ofb \
    -aria-192-cbc \
    -aria-192-cfb \
    -aria-192-cfb1 \
    -aria-192-cfb8 \
    -aria-192-ctr \
    -aria-192-ecb \
    -aria-192-ofb \
    -aria-256-cbc \
    -aria-256-cfb \
    -aria-256-cfb1 \
    -aria-256-cfb8 \
    -aria-256-ctr \
    -aria-256-ecb \
    -aria-256-ofb \
    -aria128 \
    -aria192 \
    -aria256 \
    -bf \
    -bf-cbc \
    -bf-cfb \
    -bf-ecb \
    -bf-ofb \
    -blowfish \
    -camellia-128-cbc \
    -camellia-128-cfb \
    -camellia-128-cfb1 \
    -camellia-128-cfb8 \
    -camellia-128-ctr \
    -camellia-128-ecb \
    -camellia-128-ofb \
    -camellia-192-cbc \
    -camellia-192-cfb \
    -camellia-192-cfb1 \
    -camellia-192-cfb8 \
    -camellia-192-ctr \
    -camellia-192-ecb \
    -camellia-192-ofb \
    -camellia-256-cbc \
    -camellia-256-cfb \
    -camellia-256-cfb1 \
    -camellia-256-cfb8 \
    -camellia-256-ctr \
    -camellia-256-ecb \
    -camellia-256-ofb \
    -camellia128 \
    -camellia192 \
    -camellia256 \
    -cast \
    -cast-cbc \
    -cast5-cbc \
    -cast5-cfb \
    -cast5-ecb \
    -cast5-ofb \
    -chacha20 \
    -des \
    -des-cbc \
    -des-cfb \
    -des-cfb1 \
    -des-cfb8 \
    -des-ecb \
    -des-ede \
    -des-ede-cbc \
    -des-ede-cfb \
    -des-ede-ecb \
    -des-ede-ofb \
    -des-ede3 \
    -des-ede3-cbc \
    -des-ede3-cfb \
    -des-ede3-cfb1 \
    -des-ede3-cfb8 \
    -des-ede3-ecb \
    -des-ede3-ofb \
    -des-ofb \
    -des3 \
    -des3-wrap \
    -desx \
    -desx-cbc \
    -id-aes128-wrap \
    -id-aes128-wrap-pad \
    -id-aes192-wrap \
    -id-aes192-wrap-pad \
    -id-aes256-wrap \
    -id-aes256-wrap-pad \
    -id-smime-alg-CMS3DESwrap \
    -rc2 \
    -rc2-128 \
    -rc2-40 \
    -rc2-40-cbc \
    -rc2-64 \
    -rc2-64-cbc \
    -rc2-cbc \
    -rc2-cfb \
    -rc2-ecb \
    -rc2-ofb \
    -rc4 \
    -rc4-40 \
    -seed \
    -seed-cbc \
    -seed-cfb \
    -seed-ecb \
    -seed-ofb \
    -gost89 \
    -gost89-cbc \
    -gost89-cnt \
    -gost89-cnt-12 \
    -kuznyechik-cbc \
    -kuznyechik-cfb \
    -kuznyechik-ctr \
    -kuznyechik-ctr-acpkm \
    -kuznyechik-ctr-acpkm-omac \
    -kuznyechik-ecb \
    -kuznyechik-kexp15 \
    -kuznyechik-ofb \
    -kuznyechik-mgm \
    -magma-cbc \
    -magma-ctr \
    -magma-ctr-acpkm \
    -magma-ctr-acpkm-omac \
    -magma-ecb \
    -magma-kexp15 \
    -magma-mgm
  do
    for digest in \
      blake2b512 \
      blake2s256 \
      md4 \
      md5 \
      md5-sha1 \
      ripemd \
      ripemd160 \
      rmd160 \
      sha1 \
      sha224 \
      sha256 \
      sha3-224 \
      sha3-256 \
      sha3-384 \
      sha3-512 \
      sha384 \
      sha512 \
      sha512-224 \
      sha512-256 \
      shake128 \
      shake256 \
      sm3 \
      ssl3-md5 \
      ssl3-sha1 \
      whirlpool \
      gost-mac \
      gost-mac-12 \
      kuznyechik-ctr-acpkm \
      kuznyechik-ctr-acpkm-omac \
      kuznyechik-mac \
      magma-ctr-acpkm-omac \
      magma-mac \
      md_gost12_256 \
      md_gost12_512 \
      md_gost94 \
      streebog256 \
      streebog512
    do
      printf "%-27s + %-27s: " $cipher $digest
      openssl enc $cipher -d -md $digest -pass $pass \
              -in $in -out ./$result_dir/$in$cipher-$digest -base64 # -pbkdf2
    done
  done

  echo
  read -p "openssl finished, press any key to continue"
}


read -rp "Encrypted file: " in
read -rp "Passphrase: " phrase

while :
do
  clear
  echo Encrypted file: $in
  echo Passphrase: $phrase
  echo
  echo 1 - openssl
  echo 2 - gpg
  echo 3 - ccdecrypt
  echo 4 - cryptsetup \(LUKS\)
  echo 5 - cryptsetup \(plain\)
  echo 0 - quit
  echo
  read -rp "Pick an option: " option
  echo

  case $option in
    1) decrypt_openssl;;
    2) decrypt_gpg;;
    3) decrypt_ccdecrypt;;
    4) decrypt_cryptsetup luks;;
    5) decrypt_cryptsetup plain;;
    0) break;;
    *) continue;;
  esac
done
