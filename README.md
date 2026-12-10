# Certificados Académicos en Blockchain

Proyecto de la Evaluación Final Transversal de Fundamentos de Blockchain (BCY0010, DuocUC).

DApp que registra el hash de títulos y certificados académicos en la red de pruebas Sepolia, para que cualquier persona pueda verificar su autenticidad sin exponer datos personales.

## Componentes

- `CertificadoAcademico.sol`: contrato inteligente en Solidity (emitir, revocar y verificar certificados; el certificado es intransferible).
- `index.html`: interfaz web con ethers.js (conexión de wallet, firma digital de inicio, emitir, verificar y revocar).

## Contrato desplegado

- Red: Sepolia (chainId 11155111)
- Dirección: `0x88929f816bFf4F4300261189E1f286E2B589a8AA`
- Código verificado en Etherscan: https://sepolia.etherscan.io/address/0x88929f816bFf4F4300261189E1f286E2B589a8AA#code

## Cómo probarla

1. Instala MetaMask y cambia a la red Sepolia.
2. Abre la aplicación y pulsa "Conectar wallet y firmar".
3. Verificar es público y gratis. Emitir y revocar requieren una cuenta autorizada por la institución.

## Funcionamiento

- El PDF nunca se sube: su hash SHA-256 se calcula en el navegador.
- Solo se guarda en la cadena el hash, el título, la dirección del estudiante y la fecha.
- Si el documento cambia aunque sea un carácter, el hash cambia y la verificación falla.
